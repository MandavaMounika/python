
import logging
import logging_config

logger = logging_config.logger
def register_user(user_id, username):
    logger.info(
        "User registration started",
        extra={
            "user_id": user_id,
            "status": "started"
        }
    )
    if not username:
        logger.warning(
            "Registration attempted without username",
            extra={
                "user_id": user_id,
                "status": "failed"
            }
        )
        return False
    logger.info(
        "User registered successfully",
        extra={
            "user_id": user_id,
            "status": "success"
        }
    )
    return True
def process_payment(user_id, amount):
    try:
        logger.info(
            "Payment processing started",
            extra={"user_id": user_id}
        )
        if amount <= 0:
            raise ValueError("Invalid payment amount")
        result = amount / 1
        logger.info(
            "Payment completed",
            extra={
                "user_id": user_id,
                "status": "success"
            }
        )
        return result
    except ValueError:
        logger.exception(
            "Payment validation failed",
            extra={"user_id": user_id}
        )
        return None
    except Exception:
        logger.exception(
            "Unexpected payment failure",
            extra={"user_id": user_id}
        )
        return None
def test_logging():
    logger.debug("Debug information")
    logger.info("Application started")
    logger.warning("Low disk space")
    logger.error("Database connection failed")
    logger.critical("Critical application failure")
if __name__ == "__main__":
    test_logging()
    register_user(101, "Mounika")
    register_user(102, "")
    process_payment(101, 500)
    process_payment(102, -100)
    logger.info("Health endpoint accessed: /health")