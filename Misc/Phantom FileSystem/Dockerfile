FROM alpine:3.20
RUN apk add --no-cache vsftpd
COPY vsftpd.conf /etc/vsftpd/vsftpd.conf
COPY entrypoint.sh /entrypoint.sh
COPY files/ /srv/ftp/
# root-owned and not writable: vsftpd refuses a writable anonymous root
RUN chown -R root:root /srv/ftp && chmod -R u=rwX,go=rX /srv/ftp && chmod 755 /entrypoint.sh
EXPOSE 2121 30100-30119
CMD ["/entrypoint.sh"]
