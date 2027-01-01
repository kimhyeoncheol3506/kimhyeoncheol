# issue-item-blog — 클라우드(Claude Code, Linux) 실행 메모

- **범위:** 초안까지만. 저장 위치는 `drafts/issue-item/YYYY-MM-DD_<영문-슬러그>.md`.
  - 형식은 다른 블로그 초안과 같다: 앞머리(blog, title, voice, status, checked_at, tags 10개) → 본문 → `## 이미지 아이디어` → `## 확인한 수치와 출처` → `## 검토 메모`.
- **본문 줄바꿈:** SKILL.md 3절대로 한 줄 8~15자로 끊어 쓴다. 그래야 네이버에 붙였을 때 참고 블로그와 같은 모양이 나온다.
- **그림 카드:** Node `playwright`로 HTML 카드를 렌더해 png로 저장한다. 저장소 `drafts/issue-item/`에 같은 이름으로 둔다.
- **자료:** 네이버 뉴스 최신순, 방송사 회차 소개, 공식 기사 2곳. 클라우드에서 search.naver.com과 m.blog.naver.com 공개 API에 접근되는 것을 2026-11-22에 확인했다.
- **겹침:** PC 기록 파일은 못 읽는다. 저장소 `drafts/issue-item/`와 이 블로그의 공개 글 목록 API로 확인한다. 블로그 ID가 정해진 뒤부터 가능하다.
- **업로드·예약·로그인:** 클라우드에서는 하지 않는다. PC(Aside, 또는 Handlus로 연결된 사용자 브라우저)에서 사용자가 로그인한 뒤, 사용자가 승인한 글만 올린다.
