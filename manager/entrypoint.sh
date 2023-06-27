#!/bin/bash

# export environment variables to a file so that the app can use them later
printenv > /proj-dir/.env

webappRoot=/proj-dir/webapp

cd $webappRoot

uwsgi app-dev.ini