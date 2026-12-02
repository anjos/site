{{- /* Every regular page as Markdown, for agents (rel=alternate in head.html).
       Shortcodes are rendered; the rest is the source as written. */ -}}
# {{ .Title }}
{{ with .Params.summary }}
> {{ . | plainify }}
{{ end }}
Source: {{ .Permalink }}

{{ .RenderShortcodes | strings.TrimSpace }}
