#!/bin/sh
# PUBLIC_IP is the address players connect to; passive mode advertises it.
set -e
cp /etc/vsftpd/vsftpd.conf /tmp/vsftpd.conf
if [ -n "$PUBLIC_IP" ]; then
    echo "pasv_address=$PUBLIC_IP" >> /tmp/vsftpd.conf
fi
exec vsftpd /tmp/vsftpd.conf
