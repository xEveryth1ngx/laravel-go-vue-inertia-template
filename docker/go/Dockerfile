FROM golang:1.27

ARG LOCAL_UID=1000
ARG LOCAL_GID=1000
RUN groupadd -o -g "$LOCAL_GID" app && useradd -o -m -u "$LOCAL_UID" -g "$LOCAL_GID" app \
    && mkdir -p /home/app/go/pkg/mod /home/app/.cache/go-build \
    && chown -R app:app /home/app

ENV HOME=/home/app GOPATH=/home/app/go GOCACHE=/home/app/.cache/go-build
ENV PATH=/home/app/go/bin:$PATH
USER app
WORKDIR /app
RUN go install github.com/air-verse/air@v1.67.4
CMD ["sh", "-c", "go run . migrate && air -c docker/go/air.toml"]
