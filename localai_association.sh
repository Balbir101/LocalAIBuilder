#!/bin/bash

defaults write com.apple.LaunchServices LSHandlers -array-add '
{
    LSHandlerContentType = "com.localaibuilder.project";
    LSHandlerRoleAll = "LocalAIBuilder";
}'
