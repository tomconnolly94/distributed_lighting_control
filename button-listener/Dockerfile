# pull image
#FROM python:3.7-bullseye
FROM python:3

ARG PROJDIR=/proj-dir

WORKDIR $PROJDIR

# hack to jump over PEP668
ENV PIP_BREAK_SYSTEM_PACKAGES 1

# install apt dependencies
RUN apt-get -y update
RUN apt-get install -y portaudio19-dev 

# Install pip dependencies
#RUN pip3 install -r $WORKERDIR/requirements.txt

# make directories that the program requires
#RUN mkdir /var/log/dlc-worker
#RUN chmod 0666 /var/log/dlc-worker

# run entrypoint script
WORKDIR $WEBAPPDIR
CMD ["python3", "button_listener.py"]
