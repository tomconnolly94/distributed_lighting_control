Network issue log

* Left screen plugged in overnight
* rpi became unresponsive to dlc manager
* rpi was still responsive to keyboard and screen
* wlan0 if was down and had no ipv4 address
* restarting NetworkManager fixed the issue
* Have disabled power mgmt mode on wlan0 with `nmcli connection edit` as this might be disconnecting wlan0 after a percieved lack of use. idea here - https://raspberrypi.stackexchange.com/questions/96606/make-iw-wlan0-set-power-save-off-permanent#96608
* checking overnight to see if issue reoccurs
* another option is to periodically restart NetworkManager with a cronjob - https://forums.raspberrypi.com/viewtopic.php?t=366335