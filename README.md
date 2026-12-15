[![Home Assistant Marketplace](https://img.shields.io/badge/Marketplace-Install-18BCF2.svg?style=for-the-badge&logo=homeassistant&logoColor=white)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=luuuis&repository=hass_wibeee&category=integration) [![GitHub release (latest by date)](https://img.shields.io/github/v/release/luuuis/hass_wibeee?label=Latest%20release&style=for-the-badge)](https://github.com/luuuis/hass_wibeee/releases) [![GitHub all releases](https://img.shields.io/github/downloads/luuuis/hass_wibeee/total?style=for-the-badge)](https://github.com/luuuis/hass_wibeee/releases)
<!-- ALL-CONTRIBUTORS-BADGE:START - Do not remove or modify this section -->
[![All Contributors](https://img.shields.io/github/all-contributors/luuuis/hass_wibeee?color=ee8449&style=for-the-badge)](#contributors)
<!-- ALL-CONTRIBUTORS-BADGE:END -->

# Home Assistant: Wibeee (and Mirubee) energy monitor custom component

<img src="https://github.com/luuuis/hass_wibeee/assets/161006/f0a2e9c5-0f1c-46ee-b87b-b150c0f6f84b" width="300" alt="Wibeee logo"/>

## Features

Integrates Wibeee and Mirubee energy monitoring devices into Home Assistant. Works with single and three-phase
versions.

### Sensors

Each circuit is added as its own device, with `L1`/`L2`/`L3` in the device name and in the entity ids of its sensors.

| Sensor                    | Entity ID                                          | Unit |
|---------------------------|----------------------------------------------------|:----:|
| Phase Voltage             | `sensor.wibeee_<mac>_l1_phase_voltage`             |  V   |
| Current                   | `sensor.wibeee_<mac>_l1_current`                   |  A   |
| Frequency                 | `sensor.wibeee_<mac>_l1_frequency`                 |  Hz  |
| Active Power              | `sensor.wibeee_<mac>_l1_active_power`              |  W   |
| Reactive Power            | `sensor.wibeee_<mac>_l1_reactive_power`            | var  |
| Apparent Power            | `sensor.wibeee_<mac>_l1_apparent_power`            |  VA  |
| Power Factor              | `sensor.wibeee_<mac>_l1_power_factor`              |  -   |
| Active Energy             | `sensor.wibeee_<mac>_l1_active_energy`             |  Wh  |
| Inductive Reactive Energy | `sensor.wibeee_<mac>_l1_inductive_reactive_energy` | varh |

In these entity ids `wibeee` is the id configured in the device (`WIBEEE` by default) and `<mac>` is the last 6 characters
of its MAC address, for example `sensor.wibeee_aabbcc_l1_active_power`. Sensors that were added by an older version of
this integration, or that you have renamed, keep their existing entity ids.

Three-phase devices also have sensors for the total readings across all phases. These belong to the main Wibeee device and
have no `l1`/`l2`/`l3` in the entity id, for example `sensor.wibeee_aabbcc_active_power`.

The main Wibeee device also provides these diagnostic sensors, if the device reports them:

| Sensor          | Entity ID                             |
|-----------------|---------------------------------------|
| MAC Address     | `sensor.wibeee_<mac>_mac_address`     |
| IP Address      | `sensor.wibeee_<mac>_ip_address`      |
| Firmware        | `sensor.wibeee_<mac>_firmware`        |
| Phases Sequence | `sensor.wibeee_<mac>_phases_sequence` |

<!-- ha-marketplace:exclude-start -->
## Installation

Install from the Home Assistant Marketplace (preferred) or follow the manual instructions below.

### Installation using the Marketplace

The Marketplace is built into Home Assistant 2026.11 and later.

1. [Open this integration in the Marketplace](https://my.home-assistant.io/redirect/marketplace_repository/?owner=luuuis&repository=hass_wibeee&category=integration), or go to **Settings** > **Marketplace** and search for
   `Wibeee (and Mirubee) energy monitor`.
2. Select **Install**.
3. Restart Home Assistant if prompted to do so.

<details>
  <summary>Manual installation instructions</summary>

### **Manual installation**

1. Download `hass_wibeee.zip` from the latest release in https://github.com/luuuis/hass_wibeee/releases/latest
2. Unzip into `<hass_folder>/config/custom_components`
    ```shell
    $ unzip hass_wibeee.zip -d <hass_folder>/custom_components/wibeee
    ```
3. Restart Home Assistant

</details>
<!-- ha-marketplace:exclude-end -->

# Configuration

Go to the `Integrations` page, click `Add Integration` and select the Wibeee integration or click the following button.

[![Open your Home Assistant instance and start setting up a new integration.](https://my.home-assistant.io/badges/config_flow_start.svg)](https://my.home-assistant.io/redirect/config_flow_start/?domain=wibeee)

![Configuration - Home Assistant 2021-12-29 01-08-21](https://user-images.githubusercontent.com/161006/147618048-25206d88-6f41-43db-8e0b-2a6ad9be1770.jpg)

Enter the device's IP address and the integration will detect the meter's type before adding all available sensors to
Home Assistant.

![Configuration - Home Assistant 2021-12-29 01-09-26](https://user-images.githubusercontent.com/161006/147618112-cbf0890f-d36c-4509-9901-94b65cc69229.jpg)

Optionally, configure extra template sensors for grid consumption and feed-in to use
with [Home Energy Management](https://www.home-assistant.io/home-energy-management/).
See [Sensor Examples](https://github.com/luuuis/hass_wibeee/wiki/Sensor-Examples) for suggested sensors that will help
you get the most out of the integration.

### 💡 Configuring Local Push

Your Wibeee devices must be configured to send data to Home Assistant to work correctly with this integration. Without
this configuration Home Assistant will not receive any sensors updates after the device has been configured. While
previous versions of this integration implemented polling, this is no longer supported because it has proven unreliable
and had a tendency to overwhelm the devices.

#### Step 1: configure Server URL in Wibeee (REQUIRED)

Open the Wibeee's configuration UI by going to the [Devices page](https://my.home-assistant.io/redirect/devices/) in Home
Assistant, finding your Wibee device and clicking the **Visit** link. The default username is `user` and the default password
is `user` if you have not changed them.

Once there, navigate to **Advanced Options** update
the **Server** section to contain the IP address of your Home Assistant.

| Device page | Configuration UI |
|-------------|-----------|
| <img width="335" height="279" alt="Device page" src="https://github.com/user-attachments/assets/6446c65f-246a-4f8a-b00a-c2672d230537" /> | ![Wibeee Web UI](https://community-assets.home-assistant.io/original/4X/3/4/d/34d66a091cd79ce4d12b5a9cf53f41e4c4b49612.jpeg) |

**Default**: Server URL is `nest-ingest.wibeee.com` and Server Port is 80  
**After**: Server URL is the IP address of your HA instance and Server Port is 8600

Click **Apply** to make Wibeee restart, after which it should start pushing data to the Wibeee integration within Home
Assistant. If everything was done correctly sensor data should now update every few seconds.

#### Step 2: select an upstream Cloud service (optional)

In the integration's configuration under `Cloud service to upload data to` select one of the available options.

* Choose **Local only** and the integration will listen for local push updates and will store them locally. Wibeee and
  other apps will not display sensor data.
* Choose **Wibeee Nest** and the integration will listen for local push updates and will send them to Wibeee Nest
  after storing them locally. Wibeee and other apps can be used side by side with Home Assistant.
* Choose one of the other Cloud services such as Iberdrola and SolarProfit to continue using their apps with Home
  Assistant.

<img width="400" alt="Wibeee integration options flow" src="https://github.com/user-attachments/assets/de6554ab-3b6a-426a-b244-21f714cf8ed0" />
<img width="400" alt="Wibeee integration cloud service dropdown" src="https://github.com/user-attachments/assets/a8a990ba-efcd-4ef8-97ed-670a6a5ee230" />


<!-- ha-marketplace:exclude-start -->
# Development

This project uses [uv](https://docs.astral.sh/uv/). Once uv is installed, set up the development environment and run the
tests with:

```bash
script/setup
uv run pytest
```

Some Home Assistant dependencies may be built from source, which requires a C compiler.

# Contributors

<!-- ALL-CONTRIBUTORS-LIST:START - Do not remove or modify this section -->
<!-- prettier-ignore-start -->
<!-- markdownlint-disable -->
<table>
  <tbody>
    <tr>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/luuuis"><img src="https://avatars.githubusercontent.com/u/161006?v=4?s=100" width="100px;" alt="Luis Miranda"/><br /><sub><b>Luis Miranda</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=luuuis" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/juanjoSanz"><img src="https://avatars.githubusercontent.com/u/1581524?v=4?s=100" width="100px;" alt="juanjoSanz"/><br /><sub><b>juanjoSanz</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=juanjoSanz" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="http://blog.bacao.pt/"><img src="https://avatars.githubusercontent.com/u/17479246?v=4?s=100" width="100px;" alt="André Bação"/><br /><sub><b>André Bação</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=abacao" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/alnavasa"><img src="https://avatars.githubusercontent.com/u/458370?v=4?s=100" width="100px;" alt="Alnavasa"/><br /><sub><b>Alnavasa</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=alnavasa" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/isaacrushworth2002"><img src="https://avatars.githubusercontent.com/u/140648036?v=4?s=100" width="100px;" alt="Isaac Rushworth"/><br /><sub><b>Isaac Rushworth</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=isaacrushworth2002" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/ast3citos"><img src="https://avatars.githubusercontent.com/u/26896272?v=4?s=100" width="100px;" alt="Daniel M."/><br /><sub><b>Daniel M.</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=ast3citos" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://www.reportingstandard.com/"><img src="https://avatars.githubusercontent.com/u/16385090?v=4?s=100" width="100px;" alt="Ignacio Hernandez-Ros"/><br /><sub><b>Ignacio Hernandez-Ros</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=IgnacioHR" title="Code">💻</a></td>
    </tr>
    <tr>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/edurenye"><img src="https://avatars.githubusercontent.com/u/6824576?v=4?s=100" width="100px;" alt="Eduard Reñé Claramunt"/><br /><sub><b>Eduard Reñé Claramunt</b></sub></a><br /><a href="https://github.com/luuuis/hass_wibeee/commits?author=edurenye" title="Code">💻</a></td>
      <td align="center" valign="top" width="14.28%"><a href="https://github.com/misa1515"><img src="https://avatars.githubusercontent.com/u/61636045?v=4?s=100" width="100px;" alt="misa1515"/><br /><sub><b>misa1515</b></sub></a><br /><a href="#translation-misa1515" title="Translation">🌍</a></td>
    </tr>
  </tbody>
</table>

<!-- markdownlint-restore -->
<!-- prettier-ignore-end -->
<!-- ha-marketplace:exclude-end -->


<!-- ALL-CONTRIBUTORS-LIST:END -->
