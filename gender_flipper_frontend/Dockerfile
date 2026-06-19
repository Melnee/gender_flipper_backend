FROM node:25-alpine3.22

WORKDIR /gender_flipper_frontend

RUN apk add --no-cache bash

COPY package.json yarn.lock ./
RUN yarn install --frozen-lockfile
COPY . .

CMD ["yarn", "dev", "--host"]



