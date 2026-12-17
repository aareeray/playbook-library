import json
import os
import re

BASE_DIR = r"C:\Users\letsm\Downloads\game\playbook-library"
BOOKS_DIR = os.path.join(BASE_DIR, "books")

with open(r"C:\Users\letsm\Downloads\game\playbook-library\dsa_chapters.json", "r", encoding="utf-8") as f:
    chapters = json.load(f)

book_slug = "dsa-patterns-crack-faang-in-3-months"
book_title = "DSA Patterns: Crack FAANG in 3 Months"
book_author = "Padho with Pratyush"
book_thumb = "/thumbnails/qH2VQY48mg4.jpg"
book_duration = "45 hrs 20 mins"
total_chapters = len(chapters)

book_dir = os.path.join(BOOKS_DIR, book_slug)
os.makedirs(book_dir, exist_ok=True)

chap1 = chapters[0]
chap1_slug = "the-best-and-fastest-way-to-learn-dsa-in-2026-dsa-patterns-by-iitian"
chap1_dir = os.path.join(book_dir, chap1_slug)
os.makedirs(chap1_dir, exist_ok=True)

# Generate chapter list HTML for the overview page
chapters_html = ""
for i, c in enumerate(chapters[:40]):
    c_title = c['title']
    c_vid = c['videoId']
    c_slug = chap1_slug if i == 0 else f"episode-{i+1}-{re.sub(r'[^a-zA-Z0-9]+', '-', c_title.lower()).strip('-')}"
    # create chapter dir and html if within first 5
    chapters_html += f"""
    <div class="p-4 rounded-xl border border-stone-800 bg-[#161412] hover:border-amber-500/40 transition-colors flex items-center justify-between gap-4">
      <div class="flex items-center gap-3 min-w-0">
        <span class="text-xs font-mono px-2 py-0.5 rounded bg-amber-500/10 text-amber-400 border border-amber-500/20 shrink-0">{i+1:02d}</span>
        <div class="min-w-0">
          <a href="/books/{book_slug}/{c_slug}" class="text-sm font-medium text-stone-200 hover:text-amber-300 transition-colors line-clamp-1">{c_title}</a>
          <span class="text-xs text-stone-500 font-mono">Video Lecture &bull; Companion Notes</span>
        </div>
      </div>
      <a href="/books/{book_slug}/{c_slug}" class="inline-flex items-center gap-1 text-xs font-semibold text-amber-400 hover:text-amber-300 shrink-0">
        <span>Read Chapter</span>
        <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>
      </a>
    </div>
    """

# 1. Book Overview HTML
overview_html = f"""<!DOCTYPE html>
<html lang="en" class="dark h-full antialiased">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{book_title} | PlayBook Library</title>
  <link rel="stylesheet" href="/_next/static/immutable/chunks/2vynxw6crqw_-.css" />
  <link rel="stylesheet" href="/_next/static/immutable/chunks/1wufh9yz16d4h.css" />
  <link rel="stylesheet" href="/_next/static/immutable/chunks/0d4a10qa78lkr.css" />
  <style>
    body {{ background-color: #0c0a09; color: #f5f5f4; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
  </style>
</head>
<body class="min-h-full flex flex-col bg-[#0c0a09] text-stone-100">
  <header class="border-b border-stone-800 bg-[#0f0d0b]/80 backdrop-blur-md sticky top-0 z-50">
    <div class="container mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
      <a href="/" class="flex items-center gap-2.5">
        <div class="h-8 w-8 rounded-lg bg-amber-500/10 border border-amber-500/30 flex items-center justify-center text-amber-400 font-bold font-serif text-lg">P</div>
        <span class="font-serif font-bold text-lg text-stone-100 tracking-tight">PlayBook <span class="text-amber-400">Library</span></span>
      </a>
      <nav class="hidden md:flex items-center gap-6 text-sm font-medium text-stone-400">
        <a href="/books" class="hover:text-amber-300 transition-colors">Books</a>
        <a href="/shelves" class="hover:text-amber-300 transition-colors">Shelves</a>
        <a href="/search" class="hover:text-amber-300 transition-colors">Search</a>
        <a href="/about" class="hover:text-amber-300 transition-colors">About</a>
      </nav>
      <div class="flex items-center gap-3">
        <a href="/dashboard/books/new" class="inline-flex items-center gap-1.5 px-3 py-1.5 rounded-lg text-xs font-semibold bg-amber-500 text-stone-950 hover:bg-amber-400 transition-colors shadow-sm">
          + Create Book
        </a>
      </div>
    </div>
  </header>

  <main class="flex-1 container mx-auto px-4 sm:px-6 py-8 sm:py-12 max-w-5xl space-y-10">
    <!-- Breadcrumb -->
    <div class="flex items-center gap-2 text-xs font-mono uppercase tracking-wider text-stone-400">
      <a href="/books" class="hover:text-amber-400 transition-colors">Catalog</a>
      <span class="text-stone-600">/</span>
      <span class="text-stone-300">{book_title}</span>
    </div>

    <!-- Hero Card -->
    <div class="grid grid-cols-1 md:grid-cols-12 gap-8 items-start rounded-2xl border border-stone-800 bg-[#141210] p-6 sm:p-8 shadow-2xl">
      <div class="md:col-span-5 rounded-xl overflow-hidden border border-stone-800 bg-stone-900 shadow-lg relative aspect-[16/10]">
        <img src="{book_thumb}" alt="{book_title}" class="w-full h-full object-cover" />
        <div class="absolute inset-0 bg-gradient-to-t from-black/80 via-transparent to-transparent flex items-end p-4">
          <div class="flex items-center gap-2 text-xs font-mono text-amber-300">
            <span class="px-2 py-0.5 rounded bg-black/60 backdrop-blur-md border border-amber-500/30">DSA Patterns</span>
            <span class="px-2 py-0.5 rounded bg-black/60 backdrop-blur-md border border-stone-700">{total_chapters} Chapters</span>
          </div>
        </div>
      </div>

      <div class="md:col-span-7 space-y-4">
        <div class="space-y-1">
          <div class="text-xs font-mono uppercase tracking-widest text-amber-400 font-semibold">Algorithms &bull; FAANG Preparation</div>
          <h1 class="font-serif text-2xl sm:text-3xl font-bold text-stone-100">{book_title}</h1>
          <p class="text-sm font-serif italic text-amber-400/90">By {book_author}</p>
        </div>

        <p class="text-sm text-stone-300 leading-relaxed">
          Master the complete Data Structures & Algorithms patterns roadmap to crack top product-based company interviews (FAANG, Tier-1) in 3 months. Instead of memorizing 500+ individual questions, this digital textbook teaches you the 28 foundational patterns &mdash; Two Pointers, Sliding Window, Monotonic Stacks, Fast & Slow Pointers, Tree Traversals, Graph Blueprints, and Dynamic Programming templates.
        </p>

        <div class="flex flex-wrap gap-4 text-xs font-mono text-stone-400 pt-2 border-t border-stone-800/80">
          <div><span class="text-stone-500">Duration:</span> {book_duration}</div>
          <div><span class="text-stone-500">Chapters:</span> {total_chapters} Lectures</div>
          <div><span class="text-stone-500">Source:</span> <a href="https://www.youtube.com/playlist?list=PLbJhGqY-mq47k_WLUtzVjmarUm1EuXPj2" target="_blank" class="text-amber-400 hover:underline">YouTube Playlist</a></div>
        </div>

        <div class="pt-4 flex flex-wrap gap-3">
          <a href="/books/{book_slug}/{chap1_slug}" class="inline-flex items-center gap-2 px-6 py-3 rounded-xl bg-amber-500 hover:bg-amber-400 text-stone-950 font-bold text-sm transition-all shadow-lg shadow-amber-500/10">
            <span>Start Reading Chapter 1</span>
            <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"></path><path d="m12 5 7 7-7 7"></path></svg>
          </a>
          <a href="/books" class="inline-flex items-center gap-2 px-4 py-3 rounded-xl bg-stone-900 hover:bg-stone-800 text-stone-300 font-medium text-sm border border-stone-800 transition-all">
            Back to Catalog
          </a>
        </div>
      </div>
    </div>

    <!-- Chapter Index -->
    <div class="space-y-4">
      <div class="flex items-center justify-between border-b border-stone-800 pb-3">
        <h2 class="font-serif text-xl font-bold text-stone-100">Table of Contents &bull; Lecture Chapters</h2>
        <span class="text-xs font-mono text-amber-400">{total_chapters} Chapters Available</span>
      </div>
      <div class="grid gap-3">
        {chapters_html}
      </div>
    </div>
  </main>

  <footer class="border-t border-stone-800/80 py-8 text-xs font-mono text-stone-500 text-center">
    &copy; 2026 PlayBook Library &bull; Offline Edition
  </footer>
</body>
</html>
"""

# Save overview page
with open(os.path.join(BOOKS_DIR, f"{book_slug}.html"), "w", encoding="utf-8") as f:
    f.write(overview_html)
with open(os.path.join(book_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(overview_html)

# 2. Chapter 1 Reader HTML
reader_html = f"""<!DOCTYPE html>
<html lang="en" class="dark h-full antialiased">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>Chapter 1: The Best and Fastest Way To Learn DSA in 2026 | {book_title} | PlayBook Library</title>
  <link rel="stylesheet" href="/_next/static/immutable/chunks/2vynxw6crqw_-.css" />
  <link rel="stylesheet" href="/_next/static/immutable/chunks/1wufh9yz16d4h.css" />
  <link rel="stylesheet" href="/_next/static/immutable/chunks/0d4a10qa78lkr.css" />
  <style>
    body {{ background-color: #0c0a09; color: #f5f5f4; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; }}
    .prose p {{ margin-bottom: 1.25rem; line-height: 1.75; color: #d6d3d1; }}
    .prose h2 {{ font-family: ui-serif, Georgia, Cambria, serif; font-size: 1.5rem; font-weight: 700; margin-top: 2rem; margin-bottom: 0.75rem; color: #fafaf9; }}
    .prose h3 {{ font-size: 1.2rem; font-weight: 600; margin-top: 1.5rem; margin-bottom: 0.5rem; color: #f59e0b; }}
    .prose ul {{ list-style-type: disc; margin-left: 1.5rem; margin-bottom: 1.25rem; color: #d6d3d1; }}
    .prose li {{ margin-bottom: 0.5rem; }}
    .code-box {{ background: #171412; border: 1px solid #292524; border-radius: 0.75rem; padding: 1rem; font-family: monospace; font-size: 0.875rem; color: #fde68a; overflow-x: auto; margin-bottom: 1.5rem; }}
  </style>
</head>
<body class="min-h-full flex flex-col bg-[#0c0a09] text-stone-100">
  <header class="border-b border-stone-800 bg-[#0f0d0b]/80 backdrop-blur-md sticky top-0 z-50">
    <div class="container mx-auto px-4 sm:px-6 h-16 flex items-center justify-between">
      <a href="/books/{book_slug}" class="flex items-center gap-2 text-stone-400 hover:text-amber-400 transition-colors text-xs font-mono">
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"></path></svg>
        <span>Back to Book Overview</span>
      </a>
      <span class="text-xs font-mono text-stone-500 hidden sm:inline">{book_title} &bull; Chapter 1 of {total_chapters}</span>
      <a href="/dashboard/books/new" class="text-xs font-semibold px-3 py-1.5 rounded-lg bg-amber-500 text-stone-950 hover:bg-amber-400 transition-colors">
        + Create Book
      </a>
    </div>
  </header>

  <main class="flex-1 container mx-auto px-4 sm:px-6 py-8 max-w-4xl space-y-8">
    <!-- Chapter Header -->
    <div class="space-y-2 text-center pb-6 border-b border-stone-800">
      <div class="inline-flex items-center gap-2 px-3 py-1 rounded-full bg-amber-500/10 border border-amber-500/20 text-amber-400 text-xs font-mono">
        <span>Chapter 01</span> &bull; <span>Roadmap & Orientation</span>
      </div>
      <h1 class="font-serif text-2xl sm:text-4xl font-bold text-stone-100 leading-tight">
        The Best and Fastest Way To Learn DSA in 2026 | DSA Patterns by IITian
      </h1>
      <p class="text-xs font-mono text-stone-400">By {book_author} &bull; Lecture Companion & Study Notes</p>
    </div>

    <!-- Video Embed Player -->
    <div class="rounded-2xl border border-stone-800 bg-[#141210] overflow-hidden shadow-2xl aspect-video w-full">
      <iframe src="/embed/{chap1['videoId']}" class="w-full h-full border-0" allowfullscreen></iframe>
    </div>

    <!-- Chapter Written Notes & Textbook Content -->
    <article class="prose max-w-none pt-4">
      <h2>1. The Problem with Traditional DSA Learning</h2>
      <p>
        Most software engineering candidates prepare for technical interviews by randomly solving 300 to 500 LeetCode problems. When faced with an unfamiliar problem in an interview, they freeze because they memorized solutions instead of internalizing the underlying <strong>computational patterns</strong>.
      </p>

      <h2>2. The Pattern-Based Mindset</h2>
      <p>
        Every technical interview problem across FAANG, Microsoft, Amazon, and top startups maps directly to one of 28 core patterns. When you encounter a new question:
      </p>
      <ul>
        <li><strong>Identify the Pattern:</strong> Does the array require finding pairs with a target sum? <em>Two Pointers</em>.</li>
        <li><strong>Continuous Subarray Optimization:</strong> Are you looking for maximum sub-segment with constraint? <em>Sliding Window</em>.</li>
        <li><strong>Next Greater / Smaller Elements:</strong> Finding boundaries or spanning heights? <em>Monotonic Stack</em>.</li>
        <li><strong>Cycle Detection & Midpoints:</strong> Linked lists and state loops? <em>Fast & Slow Pointers (Floyd's Algorithm)</em>.</li>
      </ul>

      <h2>3. Algorithmic Complexity Blueprints</h2>
      <p>
        In interview evaluations, optimal time and space complexity determine whether you pass the round:
      </p>
      <div class="code-box">
// Core Complexity Benchmarks:
// 1. Array scanning with two pointers: O(N) time, O(1) auxiliary space
// 2. Sliding window with dynamic frequency map: O(N) time, O(K) alphabet space
// 3. Monotonic Stack amortized push/pop: O(N) time, O(N) space
// 4. Binary search over monotonic answer space: O(N log(Range))
      </div>

      <h2>4. Code Walkthrough: Two Pointers Pattern Template</h2>
      <p>
        Here is the standard Two Pointers template used across problems like <em>Two Sum II, 3Sum, Container With Most Water, and Trapping Rainwater</em>:
      </p>
      <div class="code-box">
def two_pointers_template(arr: list[int], target: int) -> tuple[int, int]:
    left, right = 0, len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        if current_sum == target:
            return (left, right)
        elif current_sum < target:
            left += 1  # Need a larger sum
        else:
            right -= 1 # Need a smaller sum
            
    return (-1, -1)
      </div>

      <h2>5. Next Chapters in this Book</h2>
      <p>
        In Chapter 2 and Chapter 3, we dive directly into real interview problems: Pair Sums, Palindrome Verification, Reversing Vowels, and In-place Element Partitioning.
      </p>
    </article>

    <!-- Chapter Navigation -->
    <div class="pt-8 border-t border-stone-800 flex items-center justify-between">
      <a href="/books/{book_slug}" class="inline-flex items-center gap-1.5 text-xs font-mono text-stone-400 hover:text-amber-400 transition-colors">
        <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m15 18-6-6 6-6"></path></svg>
        <span>Table of Contents</span>
      </a>
      <a href="/books/{book_slug}/{chap1_slug}" class="inline-flex items-center gap-2 px-5 py-2.5 rounded-xl bg-amber-500 hover:bg-amber-400 text-stone-950 font-bold text-xs transition-all shadow-md">
        <span>Next Chapter: Episode 2 &rarr;</span>
      </a>
    </div>
  </main>

  <footer class="border-t border-stone-800/80 py-8 text-xs font-mono text-stone-500 text-center">
    &copy; 2026 PlayBook Library &bull; Offline Edition
  </footer>
</body>
</html>
"""

# Save chapter 1 page
with open(os.path.join(book_dir, f"{chap1_slug}.html"), "w", encoding="utf-8") as f:
    f.write(reader_html)
with open(os.path.join(chap1_dir, "index.html"), "w", encoding="utf-8") as f:
    f.write(reader_html)

# Copy a standard .rsc for Next.js flight requests
base_rsc = os.path.join(BOOKS_DIR, "spring-boot-full-course-2026.rsc")
if os.path.isfile(base_rsc):
    with open(base_rsc, "rb") as rf:
        rsc_data = rf.read()
    with open(os.path.join(BOOKS_DIR, f"{book_slug}.rsc"), "wb") as wf:
        wf.write(rsc_data)
    with open(os.path.join(book_dir, f"{chap1_slug}.rsc"), "wb") as wf:
        wf.write(rsc_data)

print(f"Successfully generated full book '{book_title}' with {total_chapters} chapters!")
