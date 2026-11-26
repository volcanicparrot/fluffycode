# Each target is built deliberately, e.g.:
# docker build -f editor/runtimes/Dockerfile --target python -t fluffycode/python:1 editor/runtimes
# Image builds require network access. Submission execution never pulls or downloads.

FROM python:3.12-slim AS python

FROM node:22-bookworm-slim AS node
RUN npm install --global --ignore-scripts --no-audit --no-fund typescript@5.9.3 \
    && npm install --prefix /opt/types --ignore-scripts --no-audit --no-fund @types/node@22.15.3

FROM gcc:14-bookworm AS gcc

FROM eclipse-temurin:21-jdk-jammy AS java

FROM mcr.microsoft.com/dotnet/sdk:8.0 AS dotnet
COPY NuGet.Config /opt/NuGet.Config

FROM golang:1.22-bookworm AS go

FROM rust:1.85-slim-bookworm AS rust
# rustup normally places its toolchain under /root; make the preinstalled toolchain usable by uid 1000.
ENV RUSTUP_HOME=/usr/local/rustup CARGO_HOME=/usr/local/cargo

FROM php:8.3-cli AS php

FROM ruby:3.3-slim AS ruby

FROM swift:5.10-jammy AS swift

FROM dart:3.7.3-sdk AS dart

FROM eclipse-temurin:21-jdk-jammy AS kotlin
ARG KOTLIN_VERSION=1.9.25
RUN apt-get update && apt-get install -y --no-install-recommends curl unzip ca-certificates \
    && curl --fail --location --retry 3 "https://github.com/JetBrains/kotlin/releases/download/v${KOTLIN_VERSION}/kotlin-compiler-${KOTLIN_VERSION}.zip" -o /tmp/kotlin.zip \
    && unzip -q /tmp/kotlin.zip -d /opt && rm /tmp/kotlin.zip \
    && rm -rf /var/lib/apt/lists/*
ENV PATH="/opt/kotlinc/bin:${PATH}"

FROM eclipse-temurin:21-jdk-jammy AS scala
ARG SCALA_VERSION=3.3.5
RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates \
    && curl --fail --location --retry 3 "https://github.com/scala/scala3/releases/download/${SCALA_VERSION}/scala3-${SCALA_VERSION}.tar.gz" -o /tmp/scala.tar.gz \
    && mkdir -p /opt/scala && tar -xzf /tmp/scala.tar.gz --strip-components=1 -C /opt/scala \
    && rm /tmp/scala.tar.gz && rm -rf /var/lib/apt/lists/*
ENV PATH="/opt/scala/bin:${PATH}"

FROM elixir:1.16-otp-26-slim AS elixir

FROM erlang:26-slim AS erlang

FROM node:22-bookworm-slim AS solidity
RUN npm install --global --ignore-scripts --no-audit --no-fund solc@0.8.30

FROM r-base:4.4.3 AS r

FROM julia:1.10-bookworm AS julia

FROM haskell:9.6-slim AS haskell

FROM debian:bookworm-slim AS native
RUN apt-get update && apt-get install -y --no-install-recommends bash gfortran mit-scheme iverilog \
    && rm -rf /var/lib/apt/lists/*

FROM postgres:16-bookworm AS postgres
RUN useradd --uid 1000 --create-home learner
COPY --chmod=755 postgres-run.sh /opt/fluffycode/postgres-run.sh
