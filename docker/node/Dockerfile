FROM node:24

ARG LOCAL_UID=1000
ARG LOCAL_GID=1000
RUN groupadd -o -g "$LOCAL_GID" vite && useradd -o -m -u "$LOCAL_UID" -g "$LOCAL_GID" vite \
    && mkdir -p /app/node_modules \
    && chown vite:vite /app/node_modules

ENV HOME=/home/vite
USER vite
WORKDIR /app
CMD ["sh", "-c", "npm ci && npm run dev:vite -- --host 0.0.0.0"]
