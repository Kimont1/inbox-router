FROM python:3.12-slim
WORKDIR /app
COPY router.py test_router.py ./
COPY samples/ samples/
RUN python -m unittest -v && mkdir /output && chown 10001 /output
USER 10001
WORKDIR /output
ENTRYPOINT ["python","/app/router.py"]
CMD ["/app/samples"]
