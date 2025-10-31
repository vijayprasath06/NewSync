# Student Widget Snippet

Example embed on a college site:

<div id="newsync-student-widget"></div>
<script src="https://your-frontend-host/student-widget.js"></script>
<script>
  NEWSYNC_WIDGET.init({ mountId: 'newsync-student-widget', apiBase: 'http://localhost:8000', limit: 5 });
  // apiBase should point to the backend base URL
</script>
