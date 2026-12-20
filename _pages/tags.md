---
layout: page
title: Tags
permalink: /blog/tags/
---

<p><a href="/blog/">← All posts</a></p>

{% assign sorted_tags = site.tags | sort %}
{% for tag in sorted_tags %}
<h2 id="{{ tag[0] }}">{{ tag[0] }}</h2>
<ul>
{% for post in tag[1] %}
<li><span class="post-meta">{{ post.date | date: "%Y-%m-%d" }}</span> — <a href="{{ post.url }}">{{ post.title }}</a></li>
{% endfor %}
</ul>
{% endfor %}
