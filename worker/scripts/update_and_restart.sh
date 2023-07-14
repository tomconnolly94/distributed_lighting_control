#!/bin/bash

# get script dir
SCRIPTDIR=$(dirname "$0")

# pull latest code
git pull

# stop the containers
docker stop distributed_lighting_control_worker

# remove the containers
docker container prune -f

# move to project root
cd $SCRIPTDIR/../..

# rebuild and restart containers in daemon mode
docker build -t distributed_lighting_control_worker -f worker/Dockerfile .

docker run -p 8082:8082 --restart=always --name distributed_lighting_control_worker --cap-add SYS_RAWIO --device /dev/mem --privileged -d distributed_lighting_control_worker:latest
cd -
