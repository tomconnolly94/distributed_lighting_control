# pull image
#FROM python:3.7-bullseye
FROM python:3.12

ARG PROJDIR=/proj-dir
ARG WORKERDIR=/proj-dir/worker
ARG COMMONDIR=/proj-dir/common
ARG WEBAPPDIR=$WORKERDIR/webapp

WORKDIR $PROJDIR

# Copy the current directory contents into the container
ADD ./worker $PROJDIR/worker
ADD ./common $PROJDIR/common

# hack to jump over PEP668
ENV PIP_BREAK_SYSTEM_PACKAGES=1

# install apt dependencies
RUN apt-get -y update
# RUN apt-get install -y python3-pip
# RUN apt-get install -y python-all-dev
RUN apt-get install -y portaudio19-dev 

RUN pip install --upgrade pip

# Install pip dependencies
RUN pip install -r $WORKERDIR/requirements.txt

# make directories that the program requires
RUN mkdir /var/log/dlc-worker
RUN chmod 0666 /var/log/dlc-worker

# expose the port to allow web ui access
EXPOSE 8082

# run entrypoint script
WORKDIR $WEBAPPDIR
CMD ["uwsgi", "app-dev.ini"]
