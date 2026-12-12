---
layout: inner2
title: Blog
permalink: /blog/
---

{% if site.posts.size > 0 %}
<ul class="post-list">
{% for post in site.posts %}
  <li>
    <span class="post-meta">{{ post.date | date: "%Y-%m-%d" }}</span>
    <a href="{{ post.url }}">{{ post.title }}</a>
    {% if post.excerpt %}<p>{{ post.excerpt | strip_html | truncatewords: 40 }}</p>{% endif %}
  </li>
{% endfor %}
</ul>
{% else %}
<p>Notes on data platforms, agentic AI in biotech, and personal AI systems — first post coming soon.</p>
{% endif %}
