from base64 import b64decode as b64dec

enc = "V4dXN7ZzAwZF9Kb0JfWTB1X2g0VjNfNzBfdU5kM3I1dDRuRF9IMHdfQjQ1MzY0X3cwUms1fQ==="

for i in range(4):
    try : 
      print(b64dec('a'*i + enc))
    except:
        pass
  # you just have to fix the flag prefix nexus{}
