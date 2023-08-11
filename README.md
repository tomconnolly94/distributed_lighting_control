# README #

This README would normally document whatever steps are necessary to get your application up and running.

### What is this repository for? ###

* Quick summary
* Version
* [Learn Markdown](https://bitbucket.org/tutorials/markdowndemo)

### How do I get set up? ###

* Clone the repo
* Make sure docker is installed [Docker Installation](https://raspberrytips.com/docker-on-raspberry-pi/)
* `cd` to repo root

#### Manager ####

* `cd` to `manager/` and create an file named `.env`
* Fill the `.env` add these values to the file (change the port or ip addresses if your workers have different IP addresses or the workers are running on a different port)
```
ENVIRONMENT=production
WORKER_PORT=8082
WORKER_IP_ADDRESSES=192.168.0.117,192.168.0.118
```
* `cd` to `manager/scripts`
* Run `./update_and_restart.sh`

#### Worker ####

* `cd` to `manager/scripts`
* run `./update_and_restart.sh`

### Who do I talk to? ###

* Repo owner: Tom Connolly (tom.connolly@protonmail.com)
* Please reach out with questions concerns or PR nudges!