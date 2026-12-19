# The checker with everything it needs, so nothing has to be installed on a computer or runner.
FROM docker:29-cli@sha256:cc8dfc3346c62e18fef4a763004e6a4a09edbe23c2796b5a531bc416fea27439
RUN apk add --no-cache py3-yaml py3-jsonschema
WORKDIR /gallery
COPY . .
ENTRYPOINT ["python3", "tools/gallery.py"]
