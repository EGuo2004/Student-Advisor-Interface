FROM node:24-alpine

WORKDIR /app

COPY package*.json ./
RUN npm ci --include=dev

COPY src /app/src
COPY public /app/public
COPY *.js /app
COPY index.html /app/index.html

EXPOSE 5173

ENTRYPOINT ["npm", "run", "dev"]