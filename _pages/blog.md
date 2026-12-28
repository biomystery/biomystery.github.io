---
layout: page
title: Blog
permalink: /blog/
---

<p class="lede">Agent and data systems, written in public by a computational biologist — where science, AI, and engineering meet.</p>

<p><a href="/blog/tags/">Browse by tag →</a></p>

{% if site.posts.size > 0 %}
<ul class="cards">
{% for post in site.posts %}
<li class="card card-post"><div class="card-head"><div class="card-head-text">
<span class="post-meta">{{ post.date | date: "%Y-%m-%d" }} · {% assign words = post.content | strip_html | number_of_words %}{{ words | plus: 199 | divided_by: 200 }} min read</span>
<h3><a href="{{ post.url }}">{{ post.title }}</a></h3>
</div>{% if post.image %}<a class="card-thumb" href="{{ post.url }}"><img src="{{ post.image }}" alt="" loading="lazy"></a>{% endif %}</div>
{% if post.tags %}<p class="tag-row">{% for tag in post.tags %}<a class="tag-chip" href="/blog/tags/#{{ tag }}">{{ tag }}</a>{% endfor %}</p>{% endif %}
{% if post.excerpt %}<p class="card-excerpt">{{ post.excerpt | strip_html | truncatewords: 40 }}</p>{% endif %}</li>
{% endfor %}
</ul>
{% else %}
<div class="empty">Notes on agent + data systems, governance, observability, and personal AI systems — first post coming soon.</div>
{% endif %}
