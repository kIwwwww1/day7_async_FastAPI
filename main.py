from fastapi import FastAPI, BackgroundTasks
import asyncio
import time

app = FastAPI()

def sync_tast():
    time.sleep(3)
    print('Данные отправлены')

async def async_task():
    await asyncio.sleep(3)
    print('Сделали запрос')

@app.post('/one')
async def some_router_one():
    asyncio.create_task(async_task())
    return {'Ok': True}

@app.post('/two')
async def some_router_two(bg: BackgroundTasks):
    bg.add_task(sync_tast)    
    return {'Ok': True}