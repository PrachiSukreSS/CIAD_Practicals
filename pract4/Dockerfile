FROM nginx:alpine
LABEL org.opencontainers.image.title="cloud-practical-custom-nginx"
RUN printf '%s\n' '<!doctype html><html><head><title>Docker Practical</title></head><body><h1>My Custom Docker Image</h1><p>Practical completed successfully!</p></body></html>' > /usr/share/nginx/html/index.html
EXPOSE 80