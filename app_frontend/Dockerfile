FROM node:22-alpine AS builder
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
RUN npm run build

FROM nginx:stable-alpine AS production
COPY --from=builder /app/dist /usr/share/nginx/html
# rendered with the container's environment on start
COPY nginx.conf /etc/nginx/templates/default.conf.template
EXPOSE 2048
