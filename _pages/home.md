---
layout: inner2
title: Frank Cheng's personal website
permalink: /
---

Frank Cheng — Director of Data Science at Sonoma Biotherapeutics, San Diego. Background in biophysics, systems biology, bioinformatics, and computational biology. I build data platforms and agentic AI systems for biotech, and personal AI systems for everything else. Notes written in public.

{% if site.posts.size > 0 %}
## Latest posts

<ul class="post-list">
{% for post in site.posts limit: 5 %}
  <li>
    <span class="post-meta">{{ post.date | date: "%Y-%m-%d" }}</span>
    <a href="{{ post.url }}">{{ post.title }}</a>
  </li>
{% endfor %}
</ul>
{% endif %}
