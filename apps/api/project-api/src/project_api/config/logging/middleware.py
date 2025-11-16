import uuid
import time
from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware
import logging
from datetime import datetime

logger = logging.getLogger("api")

class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        start = time.time()

        trace_id = str(uuid.uuid4())

        response = await call_next(request)

        duration = (time.time() - start) * 1000  # ms

        log_data = {
            "timestamp": datetime.utcnow().isoformat(),   # 사람이 읽을 수 있는 ISO8601
            "level": "INFO",
            "service": "api",
            "trace_id": trace_id,
            "path": request.url.path,
            "method": request.method,
            "status": response.status_code,
            "duration_ms": round(duration, 2),
            "client_ip": request.client.host,
        }

        logger.info("request_log", extra=log_data)
        return response
