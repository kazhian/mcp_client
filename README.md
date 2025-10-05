

```
uv add mcp
uv run mcp_client_npx.py 
```

### Run MCP Client that consumes own MCP Server (weather)
```
$ uv run mcp_client_weather.py 

Starting stdio_client...
Client connected, creating session...
Initializing session...
Listing tools...
Processing request of type ListToolsRequest

Available tools: meta=None nextCursor=None tools=[Tool(name='weather_tool', title=None, description='Get the current weather for a given location.', inputSchema={'properties': {'location': {'title': 'Location', 'type': 'string'}}, 'required': ['location'], 'title': 'get_weatherArguments', 'type': 'object'}, outputSchema={'properties': {'result': {'title': 'Result', 'type': 'string'}}, 'required': ['result'], 'title': 'get_weatherOutput', 'type': 'object'}, icons=None, annotations=None, meta=None)]

Invoking 'weather_tool' tool...
Processing request of type CallToolRequest
Result from 'weather_tool': [TextContent(type='text', text='The current weather in Delhi is sunny and rainy', annotations=None, meta=None)]

meta=None content=[TextContent(type='text', text='The current weather in Delhi is sunny and rainy', annotations=None, meta=None)] structuredContent={'result': 'The current weather in Delhi is sunny and rainy'} isError=False
```

### Run MCP Client that consumes Airbnb's MCP Server (weather)
```
$ uv run mcp_client_airbnb.py 

Starting stdio_client...
Client connected, creating session...
Initializing session...
[2025-10-05T14:30:13.628Z] [INFO] Airbnb MCP Server starting: {
  "version": "0.1.3",
  "ignoreRobotsTxt": true,
  "nodeVersion": "v20.14.0",
  "platform": "darwin"
}
[2025-10-05T14:30:13.631Z] [INFO] Skipping robots.txt fetch (ignored by configuration)
[2025-10-05T14:30:13.632Z] [INFO] Airbnb MCP Server running on stdio: {
  "version": "0.1.3",
  "robotsRespected": false
}
Listing tools...
Available tools: meta=None nextCursor=None tools=[Tool(name='airbnb_search'
.....
.....

this request'}}, 'required': ['id']}, outputSchema=None, icons=None, annotations=None, meta=None)]
Invoking 'airbnb_search' tool...
[2025-10-05T14:30:13.656Z] [INFO] Tool call received: {
  "tool": "airbnb_search",
  "arguments": {
    "location": "Pallavaram, Chennai"
  }
}
[2025-10-05T14:30:13.659Z] [INFO] Performing Airbnb search: {
  "location": "Pallavaram, Chennai",
  "adults": 1,
  "children": 0
}
[2025-10-05T14:30:16.509Z] [INFO] Search completed successfully: {
  "resultCount": 18
}
[2025-10-05T14:30:16.509Z] [INFO] Tool call completed: {
  "tool": "airbnb_search",
  "duration": "2853ms",
  "success": true
}
Result from 'airbnb_search': [TextContent(type='text', text='{\n  "searchUrl": "https://www.airbnb.com/s/Pallavaram%2C%20Chennai/homes?adults=1&children=0&infants=0&pets=0",\n  
.....
.....
', annotations=None, meta=None)] structuredContent=None isError=False
```