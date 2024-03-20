# pull image
FROM python:3

ARG PROJDIR=/proj-dir

WORKDIR $PROJDIR

ADD ./button-listener

# hack to jump over PEP668
ENV PIP_BREAK_SYSTEM_PACKAGES 1

# install apt dependencies
RUN apt-get -y update
RUN apt-get install -y portaudio19-dev

# run entrypoint script
WORKDIR $WEBAPPDIR
CMD ["python3", "button_listener.py"]
