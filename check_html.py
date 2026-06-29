with open(r'C:\Users\Sistemas-new\dev\public_html\NUEVA\index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Quick balance check
opens = html.count('<section')
closes = html.count('</section>')
print(f'sections: {opens} open / {closes} close')
opens_div = html.count('<div')
closes_div = html.count('</div>')
print(f'divs: {opens_div} open / {closes_div} close')
opens_a = html.count('<a ')
opens_a2 = html.count('<a>')
closes_a = html.count('</a>')
print(f'<a>: {opens_a + opens_a2} open / {closes_a} close')
opens_p = html.count('<p ')
opens_p2 = html.count('<p>')
closes_p = html.count('</p>')
print(f'<p>: {opens_p + opens_p2} open / {closes_p} close')

print('---')
print('File size:', len(html), 'chars')
print('Last 300 chars:')
print(html[-300:])
