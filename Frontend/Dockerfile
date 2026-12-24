# Use nginx to serve static files
FROM nginx:alpine

# Copy HTML files to nginx
COPY . /usr/share/nginx/html

# Expose port
EXPOSE 80

# Start nginx
CMD ["nginx", "-g", "daemon off;"]
