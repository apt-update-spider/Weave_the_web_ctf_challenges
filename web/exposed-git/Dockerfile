# Stage 1: build the web root as a git repo (flag only lives in the history)
FROM alpine:3.20 AS build
RUN apk add --no-cache git
WORKDIR /build
COPY site/ ./site/
COPY build-repo.sh .
ARG FLAG="SPA{g1t_n3v3r_f0rg3ts}"
RUN FLAG="$FLAG" sh build-repo.sh /build/site /webroot

# Stage 2: serve it with nginx (nginx happily serves /.git/ too: that's the bug)
FROM nginx:alpine
COPY --from=build /webroot /usr/share/nginx/html
EXPOSE 80
