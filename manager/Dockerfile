# use the node base image
FROM node:22

ARG PROJDIR=/proj-dir
ARG MANAGERDIR=/proj-dir/manager
ARG COMMONDIR=/proj-dir/common
ARG WEBAPPDIR=$MANAGERDIR/webapp

# Set the working directory to $PROJDIR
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
RUN apt-get install -y python3-dev
RUN apt-get install -y libffi-dev

# Install npm dependencies
RUN npm install --prefix $WEBAPPDIR/client

# run frontend static file build
RUN $WEBAPPDIR/client/node_modules/gulp/bin/gulp.js --gulpfile $WEBAPPDIR/client/build/gulpfile.js build

# install test dependencies
RUN pip3 install -r $MANAGERDIR/requirements-dev.txt

# unit testing
RUN cd manager/webapp; python3 -m unittest discover -s server/test/

# uninstall test dependencies
RUN pip3 uninstall -r -y $MANAGERDIR/requirements-dev.txt

# install prod dependencies
RUN pip3 install -r $MANAGERDIR/requirements.txt

# make directories that the program requires
RUN mkdir /var/log/dlc-manager
RUN chmod 0666 /var/log/dlc-manager


# expose the port to allow web ui access
EXPOSE 8081

# run entrypoint script
#CMD ./entrypoint.sh $WEBAPPDIR
WORKDIR $WEBAPPDIR
CMD ["uwsgi", "app-dev.ini"]
