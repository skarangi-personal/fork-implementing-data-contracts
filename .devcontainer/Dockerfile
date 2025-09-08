FROM mcr.microsoft.com/devcontainers/python:0-3.11

COPY requirements.txt /tmp/pip-tmp/
RUN pip install --no-cache-dir -r /tmp/pip-tmp/requirements.txt

# Install psql
RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends postgresql-client
# Use environment vars for connecting
ENV PGHOST='postgres'
ENV PGUSER='postgres'
ENV PGPASSWORD='secret'
ENV PGDATABASE='public'

# Install Atlas
RUN curl -sSf https://atlasgo.sh | sh -s -- -y

# Install buf
ENV BIN="/usr/local/bin"
ENV BUF_VERSION="1.57.0"
RUN curl -sSL \
    "https://github.com/bufbuild/buf/releases/download/v${BUF_VERSION}/buf-$(uname -s)-$(uname -m)" \
    -o "${BIN}/buf" && chmod +x "${BIN}/buf"

# Install PACE CLI
ENV PACE_VERSION="1.25.0"
RUN curl -sSL -O \
    "https://github.com/getstrm/cli/releases/download/v${PACE_VERSION}/pace_linux_amd64.tar.gz" && \
    tar xzf pace_linux_amd64.tar.gz && \
    mv pace "${BIN}/pace" && \
    chmod +x "${BIN}/pace"
