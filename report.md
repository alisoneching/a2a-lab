## Section 3

1. The client generates the id so it already knows the request identifier before sending it. This helps in distributed systems because if something fails (like network issues), the client can retry using the same id. That way the server can avoid doing the same work twice.

2. A server might return "working" if the task takes longer than expected, like if it needs to process a big file or call another service. The client shouldn’t treat it as an error, but instead understand that the task is still running. Ideally, the client would wait or retry later.

3. The sessionId is used to group related requests together. For example, if a user first asks for a summary and then asks to rewrite that summary, both requests should use the same sessionId so they are linked.

4. One example could be a document analysis system. The user sends:

- text: instructions like "analyze this report"
- file: the actual PDF
- data: extra structured info like region or date range
  Different agents could process each part and work together.

## Section 4

1. The --allow-unauthenticated flag makes the service public, so anyone can access it without logging in. This is useful for testing, but it also means anyone with the URL can send requests, which could be risky.

2. Cloud Run scales to zero, meaning it shuts down when not in use. This saves cost. When a request comes in after idle time, it takes a bit longer to start up again, which is called a cold start. So the first request might be slower.

## Section 5

1. Cloud Run is more general-purpose and runs containers directly. You control everything like the API and routing. Agent Engine is more specialized for AI agents and handles more things automatically, like scaling and lifecycle. So it’s easier for agent-based apps.

2. The query() method is synchronous because that’s what Agent Engine expects. But since the logic was already written as async, it uses asyncio.run() to call it. This avoids rewriting the same logic twice.

## Section 6

1. Log Output

```
[REQUEST] GET http://localhost:8000/.well-known/agent.json
[RESPONSE] 200 {"id":"echo-agent-v1","name":"Echo Agent","version":"1.0.0","description":"A simple agent that echoes back any text it receives.","url":"http://localhost:8000","capabilities":{"streaming":false,"pushN
Agent name: Echo Agent
Skills: ['Echo', 'Summarise']
[REQUEST] POST http://localhost:8000/tasks/send
[PAYLOAD] {'id': '9e2ed81e-1ffb-42d1-adee-954c934cf111', 'sessionId': None, 'message': {'role': 'user', 'parts': [{'type': 'text', 'text': 'Hello from the client!'}]}}
[RESPONSE] 200 {"id":"9e2ed81e-1ffb-42d1-adee-954c934cf111","status":{"state":"completed"},"artifacts":[{"index":0,"name":"result","parts":[{"type":"text","text":"Hello from the client!"}]}]}
Response: Hello from the client!
```

2. UML Sequence Diagram

```
User
  |
  | runs demo.py
  v
A2AClient
  |\
  | \  GET /.well-known/agent.json
  |  ------------------------------------>
  |                                       Cloud Run (A2AServer)
  |  <------------------------------------
  |      Agent Card JSON
  |
  |  POST /tasks/send
  |  payload: task JSON
  |  ------------------------------------>
  |                                       Cloud Run (A2AServer)
  |                                             |
  |                                             | calls handle_task(request)
  |                                             v
  |                                       handlers.py
  |                                             |
  |                                             | returns result text
  |                                             v
  |                                       Cloud Run (A2AServer)
  |  <------------------------------------
  |      A2A response JSON
  |
  v
User sees echoed results
(converted with AI from drawn diagram  to add to report)
```

3. If the client loses connection after sending the request, it can retry using the same id. This works because the id makes the request idempotent, meaning repeating it won’t cause problems.
