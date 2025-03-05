import utils.transport
import utils.session
FROM python:3.9-slim
WORKDIR /app
COPY user_service.py /app/user_service.py
EXPOSE 5001
CMD ["python", "user_service.py"]