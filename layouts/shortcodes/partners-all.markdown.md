{{- /* Markdown twin of partners-all.html. */ -}}
{{- range partial "partners-current.html" . }}
- {{ if reflect.IsMap . }}{{ .name }}{{ with .country }} ({{ . }}){{ end }}{{ else }}{{ . }}{{ end }}
{{- end }}
