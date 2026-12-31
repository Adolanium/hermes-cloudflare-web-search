"""Cloudflare Web Search backend for Hermes Agent."""

from hermes_sdk import Plugin

from .provider import CloudflareWebSearchProvider

plugin = Plugin()
plugin.provider(CloudflareWebSearchProvider)
