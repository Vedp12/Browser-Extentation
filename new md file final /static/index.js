async function getMarkdown(){
  const url = 'http://127.0.0.1:5000/marked-preview'
  const textContent = document.querySelector('.code-container').value

  const response = await fetch(url, {
    method: 'post',
    headers : {
      "Content-Type":"application/json"
    },
    body: JSON.stringify({
      'content': textContent
    })
  })

  // Note: add error handling accordingly

  const responseJson = await response.json()
  const markdownContent = responseJson.content

  // show the content in preview container
  document.querySelector('.preview-container').innerHTML = markdownContent

}
