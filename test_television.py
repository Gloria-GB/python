from television import Television


def test_init() -> None:
    """Test the television's initial values."""
    television = Television()

    assert str(television) == 'Power = False, Channel = 0, Volume = 0'


def test_power_on() -> None:
    """Test turning the television on."""
    television = Television()

    television.power()

    assert str(television) == 'Power = True, Channel = 0, Volume = 0'


def test_power_off() -> None:
    """Test turning the television off."""
    television = Television()

    television.power()
    television.power()

    assert str(television) == 'Power = False, Channel = 0, Volume = 0'


def test_mute_when_on() -> None:
    """Test muting an active television."""
    television = Television()

    television.power()
    television.volume_up()
    television.mute()

    assert str(television) == 'Power = True, Channel = 0, Volume = 0'


def test_unmute_when_on() -> None:
    """Test unmuting an active television."""
    television = Television()

    television.power()
    television.volume_up()
    television.mute()
    television.mute()

    assert str(television) == 'Power = True, Channel = 0, Volume = 1'


def test_mute_when_off() -> None:
    """Test that mute does not change the television while it is off."""
    television = Television()

    television.mute()

    assert str(television) == 'Power = False, Channel = 0, Volume = 0'


def test_unmute_when_off() -> None:
    """Test that mute cannot change the mute setting while powered off."""
    television = Television()

    television.power()
    television.volume_up()
    television.mute()
    television.power()
    television.mute()
    television.power()

    assert str(television) == 'Power = True, Channel = 0, Volume = 0'


def test_channel_up_when_off() -> None:
    """Test increasing the channel while the television is off."""
    television = Television()

    television.channel_up()

    assert str(television) == 'Power = False, Channel = 0, Volume = 0'


def test_channel_up_when_on() -> None:
    """Test increasing the channel while the television is on."""
    television = Television()

    television.power()
    television.channel_up()

    assert str(television) == 'Power = True, Channel = 1, Volume = 0'


def test_channel_up_past_maximum() -> None:
    """Test channel-up wrapping from the maximum to the minimum."""
    television = Television()

    television.power()

    for _ in range(4):
        television.channel_up()

    assert str(television) == 'Power = True, Channel = 0, Volume = 0'


def test_channel_down_when_off() -> None:
    """Test decreasing the channel while the television is off."""
    television = Television()

    television.channel_down()

    assert str(television) == 'Power = False, Channel = 0, Volume = 0'


def test_channel_down_past_minimum() -> None:
    """Test channel-down wrapping from the minimum to the maximum."""
    television = Television()

    television.power()
    television.channel_down()

    assert str(television) == 'Power = True, Channel = 3, Volume = 0'


def test_volume_up_when_off() -> None:
    """Test increasing the volume while the television is off."""
    television = Television()

    television.volume_up()

    assert str(television) == 'Power = False, Channel = 0, Volume = 0'


def test_volume_up_when_on() -> None:
    """Test increasing the volume while the television is on."""
    television = Television()

    television.power()
    television.volume_up()

    assert str(television) == 'Power = True, Channel = 0, Volume = 1'


def test_volume_up_while_muted() -> None:
    """Test that volume-up unmutes and adjusts the volume."""
    television = Television()

    television.power()
    television.volume_up()
    television.mute()
    television.volume_up()

    assert str(television) == 'Power = True, Channel = 0, Volume = 2'


def test_volume_up_past_maximum() -> None:
    """Test that the volume cannot increase past the maximum."""
    television = Television()

    television.power()

    for _ in range(4):
        television.volume_up()

    assert str(television) == 'Power = True, Channel = 0, Volume = 2'


def test_volume_down_when_off() -> None:
    """Test decreasing the volume while the television is off."""
    television = Television()

    television.volume_down()

    assert str(television) == 'Power = False, Channel = 0, Volume = 0'


def test_volume_down_when_on() -> None:
    """Test decreasing the volume while the television is on."""
    television = Television()

    television.power()
    television.volume_up()
    television.volume_up()
    television.volume_down()

    assert str(television) == 'Power = True, Channel = 0, Volume = 1'


def test_volume_down_while_muted() -> None:
    """Test that volume-down unmutes and adjusts the volume."""
    television = Television()

    television.power()
    television.volume_up()
    television.volume_up()
    television.mute()
    television.volume_down()

    assert str(television) == 'Power = True, Channel = 0, Volume = 1'


def test_volume_down_past_minimum() -> None:
    """Test that the volume cannot decrease below the minimum."""
    television = Television()

    television.power()
    television.volume_down()
    television.volume_down()

    assert str(television) == 'Power = True, Channel = 0, Volume = 0'