#!/bin/bash

# get script dir
SCRIPTDIR=$(dirname "$0")

# pull latest code
git pull

# stop the containers
docker stop distributed_lighting_control_manager

# remove the previous image
docker rm distributed_lighting_control_manager

# move to project root
cd $SCRIPTDIR/../..

# rebuild and restart containers in daemon mode
docker build -t distributed_lighting_control_manager -f manager/Dockerfile .

# exit if docker builds fails
if [[ $? -ne 0 ]] ; then
    exit 1
fi

docker run -p 8081:8081 --restart=always --name distributed_lighting_control_manager --env-file manager/.env -d distributed_lighting_control_manager:latest

# exit if docker run fails
if [[ $? -ne 0 ]] ; then
    exit 2
fi

cd -
