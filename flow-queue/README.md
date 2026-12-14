# flow-queue (PC 구글 플로우 썸네일 요청함)
- `inbox/<id>.json` 한 파일 = 썸네일 요청 1건. PC에서 구글 플로우(Nano Banana Pro, Pro 계정 /u/0/, 0 크레딧)로 `prompt` 그대로 2장 만든 뒤 나은 1장을 `output.path`(1080x1920, 2MB 이하)에 넣는다.
- 글자 검수(`check`)를 마친 뒤에만 업로드 큐로. 썸네일 없는 영상은 업로드 금지.
- 클라우드는 요청 json만 만든다(업로드·READY 없음). 처리한 요청은 PC에서 done/ 등으로 옮겨도 된다.
