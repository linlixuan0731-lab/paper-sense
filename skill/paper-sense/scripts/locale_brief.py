"""Stable content keys and localized display strings."""
import re

KEYS = 'glance picture findings matters limits verdict leads team terms reading note'.split()
EN = ['At a Glance','The Bigger Picture','What the Researchers Found','Why It Matters',
      'Limitations & Open Questions','Editorial Potential','Further Reporting Directions',
      'Behind the Research','Key Terms & Concepts','Sources & Further Reading','Verification note',
      'Part I — Understanding the Research','Part II — Assessing the Findings',
      'Part III — Discovering the Story','Research Resources','Research Brief','Original research',
      'Term','What it means here']
ZH = ['研究概览','研究背景与核心问题','研究发现与证据','这项研究推进了什么','局限与开放问题',
      '选题价值','值得进一步挖掘的方向','研究团队与背景','关键术语','信息来源与延伸阅读','核查说明',
      '第一部分 — 理解研究','第二部分 — 评估发现','第三部分 — 发掘故事','研究资源','研究简报',
      '原始论文','术语','在本研究中的含义']

def normalize(text, lang, labels=None):
    labels = labels or (ZH if lang == 'zh' else EN)
    if len(labels)!=len(EN) or len(set(labels))!=len(EN):
        raise ValueError('Expected 19 unique display labels')
    names = dict(zip(labels,EN))
    text = re.sub(r'^(#{1,3} )(.+)$',lambda m:m[1]+names.get(m[2],m[2]),text,flags=re.M)
    return re.sub(r'^(\*{0,2})'+re.escape(labels[10])+r'(?=\s|[：:])',
                  r'\1Verification note',text,flags=re.M)
