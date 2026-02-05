from flask import Flask, render_template, request, redirect
import pandas as pd
import os

app = Flask(__name__)

# 업로드된 파일이 저장될 폴더
UPLOAD_FOLDER = 'uploads'
if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

@app.route('/')
def index():
    # 폴더 내의 파일 목록 가져오기
    files = os.listdir(UPLOAD_FOLDER)
    files = [f for f in files if f.endswith(('.xlsx', '.csv'))]
    return render_template('index.html', files=files)

@app.route('/view/<filename>')
def view_file(filename):
    # 선택한 엑셀 파일 읽기
    filepath = os.path.join(UPLOAD_FOLDER, filename)
    try:
        # 엑셀 또는 CSV 읽기
        if filename.endswith('.csv'):
            df = pd.read_csv(filepath)
        else:
            df = pd.read_excel(filepath)
        
        # 데이터를 HTML 표로 변환
        data = df.to_dict(orient='records')
        columns = df.columns.tolist()
        return render_template('index.html', data=data, columns=columns, current_file=filename, files=os.listdir(UPLOAD_FOLDER))
    except Exception as e:
        return f"파일을 읽는 중 오류가 발생했습니다: {e}"

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return redirect('/')
    file = request.files['file']
    if file.filename == '':
        return redirect('/')
    if file:
        file.save(os.path.join(UPLOAD_FOLDER, file.filename))
        return redirect(f'/view/{file.filename}')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)