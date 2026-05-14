FROM python:3.11-slim

ENV MY_SURNAME=Малиновський

RUN mkdir /malinovskyi

COPY env_var.py /malinovskyi/
COPY 05_malinovskyi.py /malinovskyi/

WORKDIR /malinovskyi

CMD ["bash"]
