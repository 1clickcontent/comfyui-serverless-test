# Gunakan image asli sebagai base
FROM hearmeman/comfyui-wan-template:v10

# Install dependencies untuk handler
RUN pip install runpod requests

# Copy handler dan start script
COPY handler.py /handler.py
COPY start-serverless.sh /start-serverless.sh

# Environment default serverless
ENV MODE_TO_RUN=serverless

# Override CMD untuk serverless
CMD ["/start-serverless.sh"]
