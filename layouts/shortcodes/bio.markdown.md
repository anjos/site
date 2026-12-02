{{- /* The Markdown twin of bio.html: the source text, unrendered. */ -}}
{{- $key := .Get 0 | default "short" -}}
{{- with index hugo.Data.bio $key -}}
{{- . | strings.TrimSpace -}}
{{- else -}}
{{- errorf "bio shortcode: no bio variant %q in data/bio.yaml" $key -}}
{{- end -}}
