# Changelog

All notable changes to this project will be documented in this file. See [standard-version](https://github.com/conventional-changelog/standard-version) for commit guidelines.

## [4.3.7](https://github.com/luuuis/hass_wibeee/compare/v4.3.6...v4.3.7) (2026-12-22)


### Bug Fixes

* reject local push GET requests without a MAC ([#206](https://github.com/luuuis/hass_wibeee/issues/206)) ([d583b3f](https://github.com/luuuis/hass_wibeee/commit/d583b3f20f9f078e153a7482048f8f5d408e7845))


### Documentation

* add past contributors for code ([#204](https://github.com/luuuis/hass_wibeee/issues/204)) ([8614fb9](https://github.com/luuuis/hass_wibeee/commit/8614fb9aa73fcc2f29d432c6523e8c7d6eb3fc30))
* update sensor list and badges in README.md ([#226](https://github.com/luuuis/hass_wibeee/issues/226)) ([66a0050](https://github.com/luuuis/hass_wibeee/commit/66a00500bebace8afd98e36e6bf535e6fefd29a9))

## [4.3.6](https://github.com/luuuis/hass_wibeee/compare/v4.3.5...v4.3.6) (2026-11-15)


### Bug Fixes

* detect energy counter resets more accurately ([#197](https://github.com/luuuis/hass_wibeee/issues/197)) ([7832881](https://github.com/luuuis/hass_wibeee/commit/783288131a03b15dfe0c001cbc0c5f024955373d))
* update device cache after IP changes ([#199](https://github.com/luuuis/hass_wibeee/issues/199)) ([f1f88c3](https://github.com/luuuis/hass_wibeee/commit/f1f88c3ddba4e246ea96b70e3ee4f3a82641659b))

## [4.3.5](https://github.com/luuuis/hass_wibeee/compare/v4.3.4...v4.3.5) (2026-10-19)


### Bug Fixes

* retry starting the local push proxy if it can't listen ([#194](https://github.com/luuuis/hass_wibeee/issues/194)) ([7f0fad8](https://github.com/luuuis/hass_wibeee/commit/7f0fad800981430564c3441f478cac3ab6ddd15e))

## [4.3.4](https://github.com/luuuis/hass_wibeee/compare/v4.3.3...v4.3.4) (2026-07-23)


### Bug Fixes

* replace deprecated DeviceInfo via_device with via_device_id (HA 2026.8) ([#189](https://github.com/luuuis/hass_wibeee/issues/189)) ([7166df7](https://github.com/luuuis/hass_wibeee/commit/7166df72f73f3cb7640723bbab6bce5551e3f5f2))

## [4.3.3](https://github.com/luuuis/hass_wibeee/compare/v4.3.2...v4.3.3) (2026-06-28)


### Bug Fixes

* use TOTAL state class for net energy sensors ([#187](https://github.com/luuuis/hass_wibeee/issues/187)) ([07c9396](https://github.com/luuuis/hass_wibeee/commit/07c939603fd9d907fa012c55a3207c88fa7d5a61))

## [4.3.2](https://github.com/luuuis/hass_wibeee/compare/v4.3.1...v4.3.2) (2026-06-28)


### Features

* add Smilics Cloud upstream ([#185](https://github.com/luuuis/hass_wibeee/issues/185)) ([247bc97](https://github.com/luuuis/hass_wibeee/commit/247bc975a5de88e950bd98bb37f8b401f940361d))

## [4.3.1](https://github.com/luuuis/hass_wibeee/compare/v4.3.0...v4.3.1) (2026-06-12)


### Features

* add Iberdrola (wibeee.com) Nest upstream option ([#182](https://github.com/luuuis/hass_wibeee/issues/182)) ([ab784a7](https://github.com/luuuis/hass_wibeee/commit/ab784a7c8715e39e2c3402998c88a3d5f90fa303))

## [4.3.0](https://github.com/luuuis/hass_wibeee/compare/v4.2.0...v4.3.0) (2026-03-05)


### Features

* Home Assistant 2026.3.0 compatibility ([#177](https://github.com/luuuis/hass_wibeee/issues/177)) ([dc34ee2](https://github.com/luuuis/hass_wibeee/commit/dc34ee238ec48ea9f9ac93bfd7c600518e91dbb3))

## [4.2.0](https://github.com/luuuis/hass_wibeee/compare/v4.1.0...v4.2.0) (2025-12-25)


### Features

* optional throttling of sensor updates ([#162](https://github.com/luuuis/hass_wibeee/issues/162)) ([77da0ea](https://github.com/luuuis/hass_wibeee/commit/77da0eaa5a53fc3e05286cf2056f8f2404ecffc9))


### Bug Fixes

* device Total sensors not updating from Local Push ([#170](https://github.com/luuuis/hass_wibeee/issues/170)) ([fc2d669](https://github.com/luuuis/hass_wibeee/commit/fc2d66943ac6167f80a18f27e8e65e821230decf))
* skip dr.async_update_device call if IP address is unchanged ([#168](https://github.com/luuuis/hass_wibeee/issues/168)) ([881c26d](https://github.com/luuuis/hass_wibeee/commit/881c26d5375df000fb8675c753ec1528575ceb9c))


### Build System

* remove prerelease on main ([#164](https://github.com/luuuis/hass_wibeee/issues/164)) ([524e6d3](https://github.com/luuuis/hass_wibeee/commit/524e6d3456f6a37607aa85306131d1d30945916c))

## [4.1.0](https://github.com/luuuis/hass_wibeee/compare/v4.0.0...v4.1.0) (2025-12-23)

### ⚠ BREAKING CHANGES

* Polling for sensor updates no longer supported. Updates work via Local Push, meaning that
  Wibeee must be able to connect to Home Assistant on port 8600.

### Features

* update device configuration_url from Wibeee push data ([#146](https://github.com/luuuis/hass_wibeee/issues/146)) ([5ea53c1](https://github.com/luuuis/hass_wibeee/commit/5ea53c1d8cdf1c4b8de4df8308b47715b66bcd14))
* mark stale sensors as unavailable if no Local Push updates received recently ([#142](https://github.com/luuuis/hass_wibeee/issues/142)) ([42f179f](https://github.com/luuuis/hass_wibeee/commit/42f179fc47ec4aae692457804271cc5f9ab3ba07))
* remove Polling Interval and Proxy Disabled options ([#141](https://github.com/luuuis/hass_wibeee/issues/141)) ([cc044ca](https://github.com/luuuis/hass_wibeee/commit/cc044cae181d880cd0a7675546c595fe8030760f))
* **sensors:** added diagnostic sensors on device ([#137](https://github.com/luuuis/hass_wibeee/issues/137)) ([95753de](https://github.com/luuuis/hass_wibeee/commit/95753dec676fab4ee7e86bfecaa08312320b4f85))
* several improvements around the "WIBEEE is not receiving updates" repair ([#144](https://github.com/luuuis/hass_wibeee/issues/144)) ([15759bb](https://github.com/luuuis/hass_wibeee/commit/15759bb0532224461ebcbd3868aef39af6b62d1c))


### Bug Fixes

* ensure Top/Diag sensors are added before L1/L2/L3 ([#157](https://github.com/luuuis/hass_wibeee/issues/157)) ([ce1e78a](https://github.com/luuuis/hass_wibeee/commit/ce1e78aa25fc0929e86c63cf1d79e2a7cb524a53))
* **deprecation:** don't set self.config_entry on OptionsFlow ([#140](https://github.com/luuuis/hass_wibeee/issues/140)) ([8a86136](https://github.com/luuuis/hass_wibeee/commit/8a86136469cd7c5ba862c5594c2c8c7085c30ff6))


## [4.0.0](https://github.com/luuuis/hass_wibeee/compare/v3.6.9...v4.0.0) (2025-03-28)

### Features

* disable polling when polling interval is 0 ([#126](https://github.com/luuuis/hass_wibeee/issues/126)) ([2c77ae0](https://github.com/luuuis/hass_wibeee/commit/2c77ae0718404e6e5d3fd808d628c4afafd3158a))
* display a warning when we haven't received updates for 5 minutes ([#134](https://github.com/luuuis/hass_wibeee/issues/134)) ([f12a867](https://github.com/luuuis/hass_wibeee/commit/f12a867e4c65e9f778569d86e6d8f08a611e6398))
* restore sensors on startup with no Wibeee API access ([#129](https://github.com/luuuis/hass_wibeee/issues/129)) ([6665b60](https://github.com/luuuis/hass_wibeee/commit/6665b60fdd618117201603792dbeb1f82744f79f))
* update device and sensor names ([#128](https://github.com/luuuis/hass_wibeee/issues/128)) ([3e96d2a](https://github.com/luuuis/hass_wibeee/commit/3e96d2a30725257144eb73eabca7563d7d0bde6e))
* use Local-only Push mode by default (no polling) ([#127](https://github.com/luuuis/hass_wibeee/issues/127)) ([6430411](https://github.com/luuuis/hass_wibeee/commit/64304115d9e76218432c6a3de578ae19dc8efaff))


### Bug Fixes

* don't use device_class=energy for sensors using varh as the unit ([#122](https://github.com/luuuis/hass_wibeee/issues/122)) ([e33fc93](https://github.com/luuuis/hass_wibeee/commit/e33fc93ec4cb3b27646ec7e496d9e5b1a46e1ab7))

## [3.6.9](https://github.com/luuuis/hass_wibeee/compare/v3.6.8...v3.6.9) (2025-03-16)


### Bug Fixes

* async_migrate_entry error when setting version ([#112](https://github.com/luuuis/hass_wibeee/issues/112)) ([0bbb773](https://github.com/luuuis/hass_wibeee/commit/0bbb773e0c544d7220d2a5683a862d29f48aa760))
* don't set via_device attribute in device registry for 1-phase devices ([#110](https://github.com/luuuis/hass_wibeee/issues/110)) ([ce92564](https://github.com/luuuis/hass_wibeee/commit/ce9256408bda64fe69b55181cb92c6f34b0e050f))
* migrate from deprecated homeassistant.helpers.typing.EventType to homeassistant.core.Event ([#108](https://github.com/luuuis/hass_wibeee/issues/108)) ([566ce1d](https://github.com/luuuis/hass_wibeee/commit/566ce1d3a5c3c1c9ed37485c20a3eb1c14e9b4b8))

### [3.6.8](https://github.com/luuuis/hass_wibeee/compare/v3.6.7...v3.6.8) (2025-02-27)


### Bug Fixes

* broken import of NEST_NULL_UPSTREAM ([#103](https://github.com/luuuis/hass_wibeee/issues/103)) ([713f1a2](https://github.com/luuuis/hass_wibeee/commit/713f1a2cf3d269addfef8dcbb61d68ba0f779bcc))

### [3.6.7](https://github.com/luuuis/hass_wibeee/compare/v3.6.6...v3.6.7) (2025-02-27)


### Bug Fixes

* emulate Nest Cloud responses in Local-only mode ([#102](https://github.com/luuuis/hass_wibeee/issues/102)) ([15b1317](https://github.com/luuuis/hass_wibeee/commit/15b13172d083e1bf2e7cbda33171e9b9ebf5682d))

### [3.6.6](https://github.com/luuuis/hass_wibeee/compare/v3.6.5...v3.6.6) (2025-02-20)


### Bug Fixes

* update CI to use Python 3.12 ([#101](https://github.com/luuuis/hass_wibeee/issues/101)) ([0d69f2f](https://github.com/luuuis/hass_wibeee/commit/0d69f2f337aee6e4407eb4acafd7d9644fe461e6))

### [3.6.5](https://github.com/luuuis/hass_wibeee/compare/v3.6.4...v3.6.5) (2025-02-19)


### Bug Fixes

* log Wibeee Cloud response at DEBUG ([#100](https://github.com/luuuis/hass_wibeee/issues/100)) ([698d964](https://github.com/luuuis/hass_wibeee/commit/698d96490efa1a6d8167312c0e010f89c0a36424))

### [3.6.4](https://github.com/luuuis/hass_wibeee/compare/v3.6.3...v3.6.4) (2025-01-04)


### Bug Fixes

* remove usage of constants that were removed in 2025.1 ([#97](https://github.com/luuuis/hass_wibeee/issues/97)) ([c05308a](https://github.com/luuuis/hass_wibeee/commit/c05308aca5be927929f51139b422b158f836ee0b))

### [3.6.3](https://github.com/luuuis/hass_wibeee/compare/v3.6.1...v3.6.3) (2024-06-13)

### [3.6.2](https://github.com/luuuis/hass_wibeee/compare/v3.6.1...v3.6.2) (2024-06-13)

### [3.6.1](https://github.com/luuuis/hass_wibeee/compare/v3.6.0...v3.6.1) (2024-02-23)


### Bug Fixes

* disable Local Push for Active Energy Consumed/Produced ([#89](https://github.com/luuuis/hass_wibeee/issues/89)) ([5c648fc](https://github.com/luuuis/hass_wibeee/commit/5c648fcb9523d7d49d9be16f77d11cfe8dc460ed))

## [3.6.0](https://github.com/luuuis/hass_wibeee/compare/v3.5.0...v3.6.0) (2024-02-23)


### Features

* add Active Energy Consumed/Produced sensors ([#88](https://github.com/luuuis/hass_wibeee/issues/88)) ([d6edf42](https://github.com/luuuis/hass_wibeee/commit/d6edf428e850fe359ed20313e20899206d4d1565))

## [3.5.0](https://github.com/luuuis/hass_wibeee/compare/v3.4.3...v3.5.0) (2024-02-14)


### Features

* use values.xml api when polling sensor values ([#83](https://github.com/luuuis/hass_wibeee/issues/83)) ([6b18aea](https://github.com/luuuis/hass_wibeee/commit/6b18aeaf19d3beeb9cf423075de519025d28100c))


### Bug Fixes

* relax lxml requirement to increase for compatibility with older HA ([#84](https://github.com/luuuis/hass_wibeee/issues/84)) ([1cec76d](https://github.com/luuuis/hass_wibeee/commit/1cec76df094f75a3905c1bd04cb37bd5d20cadea))

### [3.4.3](https://github.com/luuuis/hass_wibeee/compare/v3.4.2...v3.4.3) (2024-01-26)


### Bug Fixes

* adds `/Wibeee/receiver` path for Local Push on older firmware ([#79](https://github.com/luuuis/hass_wibeee/issues/79)) ([4ff70ba](https://github.com/luuuis/hass_wibeee/commit/4ff70ba58fca08014a33110c60e7a5684938899a))

### [3.4.2](https://github.com/luuuis/hass_wibeee/compare/v3.4.1...v3.4.2) (2024-01-15)


### Bug Fixes

* mark sensors unavailable when polling fails ([#75](https://github.com/luuuis/hass_wibeee/issues/75)) ([435eed3](https://github.com/luuuis/hass_wibeee/commit/435eed3104df9ee119c9cb4ae392ce64055277f7))
**logging:** mask out WiFi SSID and secret before it goes into logs ([#73](https://github.com/luuuis/hass_wibeee/issues/73)) ([018bdd8](https://github.com/luuuis/hass_wibeee/commit/018bdd89f48305ffc02d70e6d661ee709128d11a))

### [3.4.1](https://github.com/luuuis/hass_wibeee/compare/v3.4.0...v3.4.1) (2023-12-22)


### Bug Fixes

* **nest:** fixed local push not enabled ([#72](https://github.com/luuuis/hass_wibeee/issues/72)) ([bcb1ac9](https://github.com/luuuis/hass_wibeee/commit/bcb1ac9b30f3718791ffd9f2bc94f37e8f970cc8))

## [3.4.0](https://github.com/luuuis/hass_wibeee/compare/v3.3.0...v3.4.0) (2023-12-20)


### Features

* **api:** support values2.xml API used by firmware >= 4.4.171 ([#70](https://github.com/luuuis/hass_wibeee/issues/70)) ([03e0455](https://github.com/luuuis/hass_wibeee/commit/03e0455532918a31162835982cd7d59dcbe2725c))
* **i18n:** added sk translations ([#71](https://github.com/luuuis/hass_wibeee/issues/71)) ([b8c99b4](https://github.com/luuuis/hass_wibeee/commit/b8c99b4716969809ebff0902db968ec380a48135))

## [3.3.0](https://github.com/luuuis/hass_wibeee/compare/v3.2.4...v3.3.0) (2023-09-25)


### Features

* add configuration option to change the upstream URL ([#62](https://github.com/luuuis/hass_wibeee/issues/62)) ([bb596f6](https://github.com/luuuis/hass_wibeee/commit/bb596f66832d42c72d01ea99afdac2e49ee5fdfe))

### [3.2.4](https://github.com/luuuis/hass_wibeee/compare/v3.2.3...v3.2.4) (2023-03-09)


### Bug Fixes

* update the IP or hostname when adding a device that's already configured ([#60](https://github.com/luuuis/hass_wibeee/issues/60)) ([8f802c2](https://github.com/luuuis/hass_wibeee/commit/8f802c217aee0483f0c274d16c475e508afb18ee))

### [3.2.3](https://github.com/luuuis/hass_wibeee/compare/v3.2.2...v3.2.3) (2023-02-27)


### Bug Fixes

* remove power factor unit to clear HA warning ([#58](https://github.com/luuuis/hass_wibeee/issues/58)) ([7f33a93](https://github.com/luuuis/hass_wibeee/commit/7f33a9391ccd802d56fa9fc2d0c6dbf9bd456fc2))

### [3.2.2](https://github.com/luuuis/hass_wibeee/compare/v3.2.1...v3.2.2) (2022-10-05)


### Bug Fixes

* correctly assign phase 4 / total values from (Nest) Local Push updates ([#47](https://github.com/luuuis/hass_wibeee/issues/47)) ([cf121e3](https://github.com/luuuis/hass_wibeee/commit/cf121e379cc609e3686b3e76253f20ff2925f555))

### [3.2.1](https://github.com/luuuis/hass_wibeee/compare/v3.2.0...v3.2.1) (2022-09-22)


### Bug Fixes

* update device and state class constants ([#21](https://github.com/luuuis/hass_wibeee/issues/21)) ([af4bd7a](https://github.com/luuuis/hass_wibeee/commit/af4bd7a0afb1a73c4b9f021836ccdfe09cdca2f9))

## [3.2.0](https://github.com/luuuis/hass_wibeee/compare/v3.1.2...v3.2.0) (2022-08-29)


### Features

* add nest proxy for Local Push support ([#39](https://github.com/luuuis/hass_wibeee/issues/39)) ([cae89ec](https://github.com/luuuis/hass_wibeee/commit/cae89ec59720805bfb5107215b64e766ed7ffbd7))

### [3.1.2](https://github.com/luuuis/hass_wibeee/compare/v3.1.1...v3.1.2) (2022-02-07)


### Bug Fixes

* energy sensors use `state_class: total_increasing` ([#34](https://github.com/luuuis/hass_wibeee/issues/34)) ([36a9a48](https://github.com/luuuis/hass_wibeee/commit/36a9a4889b7e7d2bfedc59c75f91c232d38c0edc))

### [3.1.1](https://github.com/luuuis/hass_wibeee/compare/v3.1.0...v3.1.1) (2022-01-07)


### Bug Fixes

* abort import of configuration.yaml entry if already imported ([#30](https://github.com/luuuis/hass_wibeee/issues/30)) ([c71c91a](https://github.com/luuuis/hass_wibeee/commit/c71c91a5ba1d15c5b41b062668dd28e88819e938))

## [3.1.0](https://github.com/luuuis/hass_wibeee/compare/v3.0.0...v3.1.0) (2022-01-03)


### Features

* implement device info for Wibeee sensors ([#26](https://github.com/luuuis/hass_wibeee/issues/26)) ([7938ea4](https://github.com/luuuis/hass_wibeee/commit/7938ea40577b18d0340f2804c79fadbe935ad906))


### Bug Fixes

* set HTTP errors to DEBUG level when they are going to be retried ([#25](https://github.com/luuuis/hass_wibeee/issues/25)) ([b3967f7](https://github.com/luuuis/hass_wibeee/commit/b3967f7c425bf228e7f59840b70bd374ec58bda3))

## [3.0.0](https://github.com/luuuis/hass_wibeee/compare/v2.2.3...v3.0.0) (2022-01-02)

Adds multiple device support. All entities now have a `unique_id`, which 
allows them to be customised and renamed in Home Assistant.

### ⚠ BREAKING CHANGES

* sets `unique_id` on entities, which causes HA to create new entities.
* YAML configuration is no longer supported. Existing configuration is imported as a one-off.

### Features

* add config flow for integration UI ([#22](https://github.com/luuuis/hass_wibeee/issues/22)) ([d4782d7](https://github.com/luuuis/hass_wibeee/commit/d4782d77f5ecb837515ee909fdb3ca38a4922284))
* generate entity unique_id from MAC address ([#12](https://github.com/luuuis/hass_wibeee/issues/12)) ([1f8b966](https://github.com/luuuis/hass_wibeee/commit/1f8b966612b3acfb296acde5975fd96d66f3ce9b))
* implement config options to allow changing scan_interval ([#23](https://github.com/luuuis/hass_wibeee/issues/23)) ([cbf76b0](https://github.com/luuuis/hass_wibeee/commit/cbf76b02d342c04debcde4d0468765cdc4fa8460))
* use human-friendly name for sensors with unique_id, otherwise keep the old name ([#13](https://github.com/luuuis/hass_wibeee/issues/13)) ([bb59ccb](https://github.com/luuuis/hass_wibeee/commit/bb59ccbe518264c336c465ad5fd34521cbac0b12))
* use Wibeee device name to assign Home Assistant name ([#18](https://github.com/luuuis/hass_wibeee/issues/18)) ([da3174c](https://github.com/luuuis/hass_wibeee/commit/da3174c1e9704fe816f533ef359d8469b738e380))


### Bug Fixes

* don't update entities that are disabled ([#15](https://github.com/luuuis/hass_wibeee/issues/15)) ([6474db6](https://github.com/luuuis/hass_wibeee/commit/6474db64ae02642b8e40b5df331d093181401b07))

### [2.2.3](https://github.com/luuuis/hass_wibeee/compare/v2.2.2...v2.2.3) (2021-08-31)


### Bug Fixes

* make sensors unavailable on status.xml error ([#10](https://github.com/luuuis/hass_wibeee/issues/10)) ([79dc987](https://github.com/luuuis/hass_wibeee/commit/79dc987ec24cfe75d2c254584703e79a82866120))

### [2.2.2](https://github.com/luuuis/hass_wibeee/compare/v2.2.1...v2.2.2) (2021-08-28)


### Bug Fixes

* retry failed requests with exponential backoff ([#9](https://github.com/luuuis/hass_wibeee/issues/9)) ([2fa3e6c](https://github.com/luuuis/hass_wibeee/commit/2fa3e6c3a8c0ca0dc3e395b5cd1b5037949f2acf))

### [2.2.1](https://github.com/luuuis/hass_wibeee/compare/v2.2.0...v2.2.1) (2021-08-25)


### Bug Fixes

* don't error with "Unable to create WibeeeSensor" on unknown keys ([#7](https://github.com/luuuis/hass_wibeee/issues/7)) ([a8d75c3](https://github.com/luuuis/hass_wibeee/commit/a8d75c38cf4b138c065d56187257a58f92ac8559))
* improve error logging to allow bug reports ([#8](https://github.com/luuuis/hass_wibeee/issues/8)) ([3d0297e](https://github.com/luuuis/hass_wibeee/commit/3d0297e969593fd076af3b92aa84b366224b9261))

## [2.2.0](https://github.com/luuuis/hass_wibeee/compare/v2.1.0...v2.2.0) (2021-08-25)


### Features

* add scan_interval support to allow this to be user-configured ([#6](https://github.com/luuuis/hass_wibeee/issues/6)) ([34f4019](https://github.com/luuuis/hass_wibeee/commit/34f401923d389f17f3c8b35ce3b72308a0b26e27))

## [2.1.0](https://github.com/luuuis/hass_wibeee/compare/v2.0.0...v2.1.0) (2021-08-24)


### Features

* Energy support ([#5](https://github.com/luuuis/hass_wibeee/issues/5)) ([113e60e](https://github.com/luuuis/hass_wibeee/commit/113e60ef10666f017c4fdfec54a6dc28ac525bde))


### Bug Fixes

* clean up WibeeeSensor attrs ([#4](https://github.com/luuuis/hass_wibeee/issues/4)) ([4859014](https://github.com/luuuis/hass_wibeee/commit/485901464706fbe2b2b0d52839364d6a924e7d23))

### [2.0.1](https://github.com/luuuis/hass_wibeee/compare/v2.0.0...v2.0.1) (2021-08-22)


### Bug Fixes

* removes WibeeeSensor `icon` and `unique_id` ([5230596](https://github.com/luuuis/hass_wibeee/commit/5230596b14277f7df5932fb9ca3c3e28552284a0))

## 2.0.0 (2021-08-22)


### Bug Fixes

* specify `iot_class` for custom component, add hassfest workflow ([#1](https://github.com/luuuis/hass_wibeee/issues/1)) ([6a5c9c8](https://github.com/luuuis/hass_wibeee/commit/6a5c9c86c104bb32ccb7fff3da0086fc898b4446))
