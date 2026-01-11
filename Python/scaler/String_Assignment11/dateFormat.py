def dateFormat(date_str):
    date_str = date_str.replace(' ','')
    date_str = date_str.replace(':','')

    dd, mm , yyyy = date_str.split('/')

    format1 = f"{mm}/{dd}/{yyyy}"
    format2 = f"{yyyy}/{mm}/{dd}"

    return format1 , format2

print(dateFormat("08/12/1998"))