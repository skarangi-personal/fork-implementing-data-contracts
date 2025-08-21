# See https://aka.ms/devcontainer.json for documentation on devcontainer.json properties.
# For language-specific properties, see https://aka.ms/dev-containers-non-root.
FROM mcr.microsoft.com/devcontainers/python:0-3.11

COPY requirements.txt /tmp/pip-tmp/
RUN pip install --no-cache-dir -r /tmp/pip-tmp/requirements.txt

RUN apt-get update && export DEBIAN_FRONTEND=noninteractive \
    && apt-get -y install --no-install-recommends postgresql-client   
