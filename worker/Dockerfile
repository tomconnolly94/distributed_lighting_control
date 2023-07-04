# syntax=docker/dockerfile:1
FROM python:3.10.12-bullseye

ARG PROJDIR=/proj-dir
ARG WEBAPPDIR=$PROJDIR/webapp

WORKDIR $PROJDIR

# Copy the current directory contents into the container
ADD . $PROJDIR

# install apt dependencies
RUN apt-get update
RUN apt-get install -y portaudio19-dev python-all-dev

# Install pip dependencies
RUN pip3 install -r requirements.txt

# make directories that the program requires
RUN mkdir /var/log/dlc-worker
RUN chmod 0666 /var/log/dlc-worker

# expose the port to allow web ui access
EXPOSE 8082

# run entrypoint script
WORKDIR $WEBAPPDIR
CMD ["uwsgi", "app-dev.ini"]