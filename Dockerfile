FROM python:3.15-alpine@sha256:0f9552bb28711333da16915ec146f5e6bb44a7fdac9ced15dc17c2e0206346dd AS role-assets
ARG ROLE
COPY .version /tmp/source/.version
COPY roles /tmp/source/roles
COPY shared /tmp/source/shared
COPY scripts/package_role.py /tmp/source/package_role.py
RUN python3 /tmp/source/package_role.py --role "$ROLE" --source /tmp/source --output /tmp/role-assets

# Coder runs its agent through the template's init script. OpenFlows releases
# provide their own programs; this image owns only the role assets and bootstrap.
FROM debian:trixie-slim@sha256:8aa5a7bf5a1955bddbe7d74fcdd0b91ab30e74362a8b73af672b0481b35b44a0 AS runtime
SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN apt-get update && apt-get install -y --no-install-recommends \
    ca-certificates curl git jq procps python3 sudo \
    && rm -rf /var/lib/apt/lists/*
RUN groupadd --gid 1000 coder \
    && useradd --uid 1000 --gid coder --create-home --shell /bin/bash coder \
    && printf '%s\n' 'coder ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/coder \
    && chmod 0440 /etc/sudoers.d/coder \
    && mkdir -p /home/coder/workspace /home/coder/.openflows \
    && chown -R coder:coder /home/coder

ARG ROLE
COPY --from=role-assets /tmp/role-assets/ /opt/openflows/orchestration/
COPY scripts/openflows-runtime /usr/local/bin/openflows-runtime
COPY runtime/lib/bootstrap.sh /opt/openflows/runtime/lib/bootstrap.sh
COPY runtime/bin/openflows-credential-refresh /opt/openflows/runtime/bin/openflows-credential-refresh
COPY runtime/VERSION /opt/openflows/runtime/VERSION
RUN chmod 0755 /usr/local/bin/openflows-runtime /opt/openflows/runtime/bin/openflows-credential-refresh \
    && chmod 0644 /opt/openflows/runtime/lib/bootstrap.sh /opt/openflows/runtime/VERSION \
    && find /opt/openflows/orchestration/plugin/hooks -type f -name '*.sh' -exec chmod 0755 {} +

ENV PATH="/opt/openflows/programs:${PATH}" \
    HOME=/home/coder \
    OPENFLOWS_IMAGE_ROLE=$ROLE \
    OPENFLOWS_ROLE=$ROLE \
    OPENFLOWS_ASSET_ROOT=/opt/openflows/orchestration

USER coder
WORKDIR /home/coder/workspace
