FROM python:3.12-slim-bookworm

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

RUN useradd --create-home --shell /usr/sbin/nologin ga424 \
	&& mkdir logs qr_codes \
	&& chown ga424:ga424 logs qr_codes

COPY --chown=ga424:ga424 . .

USER ga424

ENTRYPOINT ["python", "main.py"]
CMD ["--url", "http://github.com/ga424"]
