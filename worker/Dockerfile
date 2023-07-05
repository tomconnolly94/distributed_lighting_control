# syntax=docker/dockerfile:1
FROM python:3.10.12-bullseye

ARG PROJDIR=/proj-dir
ARG MANAGERDIR=/proj-dir/manager
ARG COMMONDIR=/proj-dir/common
ARG WEBAPPDIR=$MANAGERDIR/webapp

WORKDIR $PROJDIR

# Copy the current directory contents into the container
ADD ./manager $PROJDIR/manager
ADD ./common $PROJDIR/common

# hack to jump over PEP668
ENV PIP_BREAK_SYSTEM_PACKAGES 1

# install apt dependencies
RUN apt-get update
RUN apt-get install -y python3
RUN apt-get install -y python3-pip
RUN apt-get install -y python-all-dev
RUN apt-get install -y portaudio19-dev 

# Install pip dependencies
RUN pip3 install -r $MANAGERDIR/requirements.txt

# make directories that the program requires
RUN mkdir /var/log/dlc-worker
RUN chmod 0666 /var/log/dlc-worker

# expose the port to allow web ui access
EXPOSE 8082

# run entrypoint script
WORKDIR $WEBAPPDIR
CMD ["uwsgi", "app-dev.ini"]