import asyncio
import logging
from datetime import timedelta

from pytest_homeassistant.common import load_fixture
from pytest_homeassistant.test_util.aiohttp import AiohttpClientMocker

from custom_components.wibeee import api

DEVICE_INFO = api.DeviceInfo(id='X', macAddr='111111111111', softVersion='4.4.124', model='WB3', ipAddr='10.10.10.100')
TIMEOUT = timedelta(seconds=5)


async def test_fetch_device_info(aioclient_mock: AiohttpClientMocker):
    values_url = 'http://1.2.3.4/services/user/values.xml?var=X.macAddr&X.softVersion&X.model&X.ipAddr'
    aioclient_mock.get('http://1.2.3.4/services/user/devices.xml', text='<devices><id>X</id></devices>')
    aioclient_mock.get(values_url, text=load_fixture('test_api_values.xml'))

    async with aioclient_mock.create_session(asyncio.get_running_loop()) as session:
        wibeee = api.WibeeeAPI(session, '1.2.3.4', timeout=TIMEOUT)
        device_info = await wibeee.async_fetch_device_info()

    assert device_info == DEVICE_INFO
    # the mocker ignores query params that have no value, so check the whole URL here.
    assert str(aioclient_mock.mock_calls[-1][1]) == values_url


async def test_fetch_values(aioclient_mock: AiohttpClientMocker, caplog):
    caplog.set_level(logging.DEBUG)
    aioclient_mock.get('http://1.2.3.4/services/user/values.xml?id=WIBEEE', text=load_fixture('test_api_values.xml'))

    async with aioclient_mock.create_session(asyncio.get_running_loop()) as session:
        wibeee = api.WibeeeAPI(session, '1.2.3.4', timeout=TIMEOUT)
        values = await wibeee.async_fetch_values("WIBEEE")

    assert values.items() >= ({
        'macAddr': '11:11:11:11:11:11',
        'softVersion': '4.4.124',
        'model': 'WB3',
        'ipAddr': '10.10.10.100',
        'ssid': '**REDACTED**',
        'securKey': '**REDACTED**',
        'vrms2': '235.06',
    }).items()

    secrets = {
        'securKey': 'MY_WIFI_PASS',
        'ssid': 'MY_SSID',
    }
    for k, v in secrets.items():
        assert k in caplog.text
        assert v not in caplog.text
