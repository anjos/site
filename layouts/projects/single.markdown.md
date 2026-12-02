{{- /* A project as Markdown: the page itself plus its partners and resolved
       research outputs, which on the HTML page come from front matter and
       data/outputs.json rather than from the body. Same lookup as single.html. */ -}}
# {{ .Title }}

> {{ .Params.summary | plainify }}

Source: {{ .Permalink }}
{{- with .Params.partners }}

Partners:
{{ range . }}
- {{ if reflect.IsMap . }}{{ .name }}{{ with .country }} ({{ . }}){{ end }}{{ else }}{{ . }}{{ end }}
{{- end }}
{{- end }}

{{ .RenderShortcodes | strings.TrimSpace }}
{{- $data := hugo.Data.outputs.entries | default (slice) }}
{{- with .Params.research_outputs }}

## Research outputs
{{ range . }}
{{- $r := . | lower }}
{{- $match := where $data "doi" $r }}
{{- if not $match }}{{ $match = where $data "key" $r }}{{ end }}
{{- with index $match 0 }}
- {{ .title }} ({{ .type }}, {{ .year }}){{ with .container }}. {{ . }}{{ end }}{{ with .doi }}. https://doi.org/{{ . }}{{ else }}{{ with .url }}. {{ . }}{{ end }}{{ end }}{{ with .software }}. Code: {{ . }}{{ end }}
{{- end }}
{{- end }}
{{- end }}
{{- $id := .File.ContentBaseName }}
{{- with where (where site.RegularPages "Section" "theses") "Params.projects" "intersect" (slice $id) }}

## Supervised theses
{{ range .ByDate.Reverse }}
- [{{ .Title }}]({{ .Permalink }}){{ with .Params.summary }}: {{ . | plainify }}{{ end }}
{{- end }}
{{- end }}
