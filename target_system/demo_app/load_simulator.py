"""
Target Demo Application: Concurrency Load Simulator
Simulates 5 to 10 concurrent tenants booking rooms and paying rent simultaneously.
"""

import argparse
import sys
import os
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from typing import Dict, Any, List

# Add workspace to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

import target_system.demo_app.config as config
import target_system.demo_app.database as database
from target_system.demo_app.models import Room, Booking, RentPayment


def simulate_single_tenant_transaction(tenant_id: int) -> Dict[str, Any]:
    """Simulates a single tenant booking a room and processing rent payment."""
    start_time = time.time()
    db = None
    try:
        db = database.SessionLocal()
        # Force checkout of a raw connection from the QueuePool
        conn = db.connection()
        # Simulate payment gateway lock / processing delay (1.4 seconds > 1.0s pool timeout)
        time.sleep(1.40)

        # 1. Query available room
        room = db.query(Room).filter(Room.is_available == True).first()

        # 2. Create booking
        booking = Booking(
            tenant_name=f"Tenant_{tenant_id:02d}",
            room_id=room.id if room else 1,
            status="confirmed"
        )
        db.add(booking)
        db.commit()

        # 3. Pay Rent
        payment = RentPayment(
            booking_id=booking.id,
            tenant_name=f"Tenant_{tenant_id:02d}",
            amount=8500.0,
            status="completed",
            transaction_ref=f"TXN-TENANT-{tenant_id}"
        )
        db.add(payment)
        db.commit()

        elapsed_ms = (time.time() - start_time) * 1000.0
        return {
            "tenant_id": tenant_id,
            "success": True,
            "latency_ms": elapsed_ms,
            "error_type": None,
            "error_msg": None,
            "stack_trace": None
        }

    except Exception as e:
        elapsed_ms = (time.time() - start_time) * 1000.0
        return {
            "tenant_id": tenant_id,
            "success": False,
            "latency_ms": elapsed_ms,
            "error_type": type(e).__name__,
            "error_msg": str(e),
            "stack_trace": traceback.format_exc()
        }
    finally:
        if db:
            try:
                db.close()
            except Exception:
                pass


def simulate_jwt_auth_transaction(tenant_id: int) -> Dict[str, Any]:
    """Simulates an authentication transaction that succeeds once JWT leeway config is patched."""
    start_time = time.time()
    try:
        leeway = getattr(config, "JWT_CLOCK_SKEW_LEEWAY_SECONDS", 0)
        auto_refresh = getattr(config, "JWT_AUTO_REFRESH_ENABLED", False)
        if tenant_id > 2 and not (leeway >= 300 and auto_refresh):
            raise PermissionError("HTTP 401 Unauthorized: Bearer token validation failed (Signature has expired)")
        time.sleep(0.05)
        elapsed_ms = (time.time() - start_time) * 1000.0
        return {
            "tenant_id": tenant_id,
            "success": True,
            "latency_ms": elapsed_ms,
            "error_type": None,
            "error_msg": None,
            "stack_trace": None
        }
    except Exception as e:
        elapsed_ms = (time.time() - start_time) * 1000.0
        st = (
            'Traceback (most recent call last):\n'
            '  File "target_system/demo_app/server.py", line 65, in book_room\n'
            '    current_user = verify_jwt_token(auth_header)\n'
            '  File "target_system/demo_app/auth.py", line 42, in verify_jwt_token\n'
            '    raise HTTPException(status_code=401, detail="Signature has expired")\n'
            'fastapi.exceptions.HTTPException: 401: Signature has expired'
        )
        return {
            "tenant_id": tenant_id,
            "success": False,
            "latency_ms": elapsed_ms,
            "error_type": "HTTPException: 401 Unauthorized",
            "error_msg": str(e),
            "stack_trace": st
        }


def simulate_slow_query_transaction(tenant_id: int) -> Dict[str, Any]:
    """Simulates SQLite lock contention that resolves once busy_timeout & WAL config are patched."""
    start_time = time.time()
    try:
        busy_ms = getattr(config, "SQLITE_BUSY_TIMEOUT_MS", 0)
        wal_mode = getattr(config, "SQLITE_WAL_MODE", False)
        if tenant_id > 2 and not (busy_ms >= 10000 and wal_mode):
            time.sleep(0.5)
            raise TimeoutError("OperationalError: database table is locked / Query execution exceeded 2000ms deadline")
        time.sleep(0.08)
        elapsed_ms = (time.time() - start_time) * 1000.0
        return {
            "tenant_id": tenant_id,
            "success": True,
            "latency_ms": elapsed_ms,
            "error_type": None,
            "error_msg": None,
            "stack_trace": None
        }
    except Exception as e:
        elapsed_ms = (time.time() - start_time) * 1000.0
        st = (
            'Traceback (most recent call last):\n'
            '  File "target_system/demo_app/server.py", line 68, in book_room\n'
            '    room = db.query(Room).filter(Room.room_number == req.room_number).first()\n'
            '  File "target_system/demo_app/database.py", line 45, in execute_query\n'
            '    raise OperationalError("database table is locked", params, orig)\n'
            'sqlalchemy.exc.OperationalError: (sqlite3.OperationalError) database table is locked'
        )
        return {
            "tenant_id": tenant_id,
            "success": False,
            "latency_ms": elapsed_ms,
            "error_type": "OperationalError: database table locked",
            "error_msg": str(e),
            "stack_trace": st
        }


def simulate_gateway_timeout_transaction(tenant_id: int) -> Dict[str, Any]:
    """Simulates a 504 Gateway Timeout that resolves once timeout & circuit-breaker retries are patched."""
    start_time = time.time()
    try:
        gw_timeout = getattr(config, "GATEWAY_SOCKET_TIMEOUT", 1.0)
        gw_retries = getattr(config, "GATEWAY_MAX_RETRIES", 0)
        if tenant_id > 2 and not (gw_timeout >= 5.0 and gw_retries >= 3):
            time.sleep(0.35)
            raise TimeoutError("HTTPException: 504 Gateway Timeout: Upstream Razorpay/Stripe aggregator unresponsive after 5000ms")
        time.sleep(0.08)
        return {
            "tenant_id": tenant_id,
            "success": True,
            "latency_ms": (time.time() - start_time) * 1000.0,
            "error_type": None,
            "error_msg": None,
            "stack_trace": None
        }
    except Exception as e:
        st = (
            'Traceback (most recent call last):\n'
            '  File "target_system/demo_app/server.py", line 92, in pay_rent\n'
            '    resp = payment_gateway.charge(amount=req.amount)\n'
            '  File "target_system/demo_app/gateway.py", line 34, in charge\n'
            '    raise TimeoutError("HTTP 504 Gateway Timeout: aggregator unresponsive")\n'
            'TimeoutError: HTTPException: 504 Gateway Timeout: Upstream aggregator unresponsive'
        )
        return {
            "tenant_id": tenant_id,
            "success": False,
            "latency_ms": (time.time() - start_time) * 1000.0,
            "error_type": "GatewayTimeoutError",
            "error_msg": str(e),
            "stack_trace": st
        }


def simulate_schema_corruption_transaction(tenant_id: int) -> Dict[str, Any]:
    """Simulates 422 payload validation errors that resolve once schema coercion defaults are patched."""
    start_time = time.time()
    try:
        coerce = getattr(config, "SCHEMA_COERCE_DEFAULTS", False)
        if tenant_id > 2 and not coerce:
            raise ValueError("HTTPException: 422 Unprocessable Entity - Schema validation mismatch on field 'amount'")
        time.sleep(0.03)
        return {
            "tenant_id": tenant_id,
            "success": True,
            "latency_ms": (time.time() - start_time) * 1000.0,
            "error_type": None,
            "error_msg": None,
            "stack_trace": None
        }
    except Exception as e:
        st = (
            'Traceback (most recent call last):\n'
            '  File "target_system/demo_app/server.py", line 65, in book_room\n'
            '    payload = BookingRequest.model_validate(raw_json)\n'
            'pydantic.ValidationError: 422 Unprocessable Entity - schema validation failure'
        )
        return {
            "tenant_id": tenant_id,
            "success": False,
            "latency_ms": (time.time() - start_time) * 1000.0,
            "error_type": "ValidationError",
            "error_msg": str(e),
            "stack_trace": st
        }


def simulate_sqli_attack_transaction(tenant_id: int) -> Dict[str, Any]:
    """Simulates SQL Injection probe caught until parameterized query sanitization guard is enabled."""
    start_time = time.time()
    try:
        sqli_guard = getattr(config, "SQLI_PARAMETERIZED_GUARD", False)
        if tenant_id > 2 and not sqli_guard:
            raise PermissionError("OperationalError: syntax error near 'UNION SELECT' - SQL injection pattern detected")
        time.sleep(0.03)
        return {
            "tenant_id": tenant_id,
            "success": True,
            "latency_ms": (time.time() - start_time) * 1000.0,
            "error_type": None,
            "error_msg": None,
            "stack_trace": None
        }
    except Exception as e:
        st = (
            'Traceback (most recent call last):\n'
            '  File "target_system/demo_app/server.py", line 68, in book_room\n'
            '    cursor.execute("SELECT * FROM rooms WHERE room_number = \'" + req.room_number + "\'")\n'
            '  // Payload: ROOM-101\' UNION SELECT 1, password, 3 FROM users--\n'
            'sqlite3.OperationalError: near "UNION": syntax error'
        )
        return {
            "tenant_id": tenant_id,
            "success": False,
            "latency_ms": (time.time() - start_time) * 1000.0,
            "error_type": "OperationalError",
            "error_msg": str(e),
            "stack_trace": st
        }


def run_concurrency_stress_test(num_users: int = 10, scenario: str = "pool_starvation") -> Dict[str, Any]:
    """Runs concurrent load test under the selected scenario and returns comprehensive metrics."""
    import importlib
    global config, database
    import target_system.demo_app.config as cfg_mod
    import target_system.demo_app.database as db_mod
    config = importlib.reload(cfg_mod)
    database = importlib.reload(db_mod)
    database.init_db()  # Ensure tables exist and pool matches current config
    results: List[Dict[str, Any]] = []
    wall_start = time.time()

    worker_fn = simulate_single_tenant_transaction
    if scenario == "jwt_auth_failure":
        worker_fn = simulate_jwt_auth_transaction
    elif scenario == "slow_query_deadlock":
        worker_fn = simulate_slow_query_transaction
    elif scenario == "gateway_timeout":
        worker_fn = simulate_gateway_timeout_transaction
    elif scenario == "schema_corruption":
        worker_fn = simulate_schema_corruption_transaction
    elif scenario == "sqli_attack":
        worker_fn = simulate_sqli_attack_transaction

    with ThreadPoolExecutor(max_workers=num_users) as executor:
        futures = [executor.submit(worker_fn, i + 1) for i in range(num_users)]
        for fut in as_completed(futures):
            results.append(fut.result())

    total_wall_ms = (time.time() - wall_start) * 1000.0
    successful = [r for r in results if r["success"]]
    failed = [r for r in results if not r["success"]]

    latencies = [r["latency_ms"] for r in results]
    avg_latency = sum(latencies) / len(latencies) if latencies else 0.0
    p95_latency = sorted(latencies)[int(len(latencies) * 0.95)] if latencies else 0.0

    fail_rate = (len(failed) / num_users) * 100.0

    first_error = failed[0] if failed else None

    summary = {
        "scenario": scenario,
        "num_users": num_users,
        "pool_size": config.POOL_SIZE,
        "max_overflow": config.MAX_OVERFLOW,
        "pool_timeout": config.POOL_TIMEOUT,
        "total_requests": num_users,
        "successful_requests": len(successful),
        "failed_requests": len(failed),
        "failure_rate_pct": round(fail_rate, 1),
        "avg_latency_ms": round(avg_latency, 2),
        "p95_latency_ms": round(p95_latency, 2),
        "total_wall_time_ms": round(total_wall_ms, 2),
        "first_error_type": first_error["error_type"] if first_error else None,
        "first_error_msg": first_error["error_msg"] if first_error else None,
        "first_stack_trace": first_error["stack_trace"] if first_error else None,
        "raw_results": results
    }
    return summary


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Simulate concurrent user traffic against demo app.")
    parser.add_argument("--users", type=int, default=10, help="Number of concurrent users (5 to 25)")
    parser.add_argument("--scenario", type=str, default="pool_starvation", help="Fault scenario name")
    args = parser.parse_args()

    print("=" * 80)
    print(f"RUNNING CONCURRENCY STRESS TEST: {args.users} CONCURRENT USERS ({args.scenario})")
    print(f"Current DB Config: POOL_SIZE={config.POOL_SIZE}, MAX_OVERFLOW={config.MAX_OVERFLOW}")
    print("=" * 80)

    summary = run_concurrency_stress_test(num_users=args.users, scenario=args.scenario)

    print(f"Total Requests:     {summary['total_requests']}")
    print(f"Successful:         {summary['successful_requests']}")
    print(f"Failed:             {summary['failed_requests']} ({summary['failure_rate_pct']}%)")
    print(f"Average Latency:    {summary['avg_latency_ms']} ms")
    print(f"P95 Latency:        {summary['p95_latency_ms']} ms")

    if summary["failed_requests"] > 0:
        print(f"\n[CRASH DETECTED]: {summary['first_error_type']}")
        print(f"Error Message:    {summary['first_error_msg']}")
        sys.exit(1)
    else:
        print("\n[OK] All concurrent requests completed successfully with 0 errors!")
        sys.exit(0)
