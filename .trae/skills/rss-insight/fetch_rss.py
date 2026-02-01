import urllib.request
import xml.etree.ElementTree as ET
import json
import sys
import ssl
from datetime import datetime
from email.utils import parsedate_to_datetime

def fetch_rss(url):
    try:
        # Handle SSL context (ignore verification for simplicity in some envs, but generally safe to keep default)
        ctx = ssl.create_default_context()
        ctx.check_hostname = False
        ctx.verify_mode = ssl.CERT_NONE
        
        req = urllib.request.Request(
            url, 
            headers={'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.114 Safari/537.36'}
        )
        
        with urllib.request.urlopen(req, context=ctx, timeout=10) as response:
            data = response.read()
            
        return data
    except Exception as e:
        print(json.dumps({"error": str(e)}))
        sys.exit(1)

def parse_rss(xml_data):
    try:
        root = ET.fromstring(xml_data)
        
        # Check if it's RSS or Atom
        tag = root.tag.lower()
        is_atom = 'feed' in tag
        
        feed_info = {
            "title": "",
            "items": []
        }
        
        if is_atom:
            # Atom parsing
            title_elem = root.find('{http://www.w3.org/2005/Atom}title')
            if title_elem is not None:
                feed_info["title"] = title_elem.text
                
            entries = root.findall('{http://www.w3.org/2005/Atom}entry')
            for entry in entries:
                item = {}
                title = entry.find('{http://www.w3.org/2005/Atom}title')
                link = entry.find('{http://www.w3.org/2005/Atom}link')
                summary = entry.find('{http://www.w3.org/2005/Atom}summary')
                content = entry.find('{http://www.w3.org/2005/Atom}content')
                updated = entry.find('{http://www.w3.org/2005/Atom}updated')
                published = entry.find('{http://www.w3.org/2005/Atom}published')
                
                item["title"] = title.text if title is not None else "No Title"
                item["link"] = link.attrib.get('href') if link is not None else ""
                
                # Prefer summary, fall back to content
                desc_text = ""
                if summary is not None and summary.text:
                    desc_text = summary.text
                elif content is not None and content.text:
                    desc_text = content.text
                item["description"] = desc_text
                
                # Date
                date_str = updated.text if updated is not None else (published.text if published is not None else "")
                item["date"] = date_str
                
                feed_info["items"].append(item)
                
        else:
            # RSS 2.0 parsing
            channel = root.find('channel')
            if channel is not None:
                title_elem = channel.find('title')
                if title_elem is not None:
                    feed_info["title"] = title_elem.text
                    
                items = channel.findall('item')
                for rss_item in items:
                    item = {}
                    title = rss_item.find('title')
                    link = rss_item.find('link')
                    description = rss_item.find('description')
                    pubDate = rss_item.find('pubDate')
                    
                    item["title"] = title.text if title is not None else "No Title"
                    item["link"] = link.text if link is not None else ""
                    item["description"] = description.text if description is not None else ""
                    item["date"] = pubDate.text if pubDate is not None else ""
                    
                    feed_info["items"].append(item)
                    
        return feed_info
        
    except Exception as e:
        print(json.dumps({"error": f"Parsing error: {str(e)}"}))
        sys.exit(1)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({"error": "No URL provided"}))
        sys.exit(1)
        
    url = sys.argv[1]
    xml_data = fetch_rss(url)
    parsed_data = parse_rss(xml_data)
    
    # Limit to top 10 items to avoid huge JSON
    parsed_data["items"] = parsed_data["items"][:10]
    
    print(json.dumps(parsed_data, indent=2))
