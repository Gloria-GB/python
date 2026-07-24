class Television:
    """
    Represents a television with power, mute, channel,
    and volume controls.
    """

    MIN_VOLUME = 0
    MAX_VOLUME = 2
    MIN_CHANNEL = 0
    MAX_CHANNEL = 3

    def __init__(self) -> None:
        """Set the television's default values."""
        self.__status: bool = False
        self.__muted: bool = False
        self.__volume: int = self.MIN_VOLUME
        self.__channel: int = self.MIN_CHANNEL

    def power(self) -> None:
        """Turn the television on or off."""
        self.__status = not self.__status

    def mute(self) -> None:
        """
        Mute or unmute the television.

        The mute setting can only be changed when the television is on.
        """
        if self.__status:
            self.__muted = not self.__muted

    def channel_up(self) -> None:
        """
        Increase the television channel by one.

        If the television is on the maximum channel, the channel
        wraps around to the minimum channel.
        """
        if self.__status:
            if self.__channel == self.MAX_CHANNEL:
                self.__channel = self.MIN_CHANNEL
            else:
                self.__channel += 1

    def channel_down(self) -> None:
        """
        Decrease the television channel by one.

        If the television is on the minimum channel, the channel
        wraps around to the maximum channel.
        """
        if self.__status:
            if self.__channel == self.MIN_CHANNEL:
                self.__channel = self.MAX_CHANNEL
            else:
                self.__channel -= 1

    def volume_up(self) -> None:
        """
        Increase the television volume by one.

        The volume cannot go above the maximum volume. Changing
        the volume while muted automatically unmutes the television.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume < self.MAX_VOLUME:
                self.__volume += 1

    def volume_down(self) -> None:
        """
        Decrease the television volume by one.

        The volume cannot go below the minimum volume. Changing
        the volume while muted automatically unmutes the television.
        """
        if self.__status:
            if self.__muted:
                self.__muted = False

            if self.__volume > self.MIN_VOLUME:
                self.__volume -= 1

    def __str__(self) -> str:
        """
        Return the current power, channel, and displayed volume.

        A muted television displays a volume of zero without changing
        the television's stored volume.
        """
        displayed_volume = (
            self.MIN_VOLUME if self.__muted else self.__volume
        )

        return (
            f'Power = {self.__status}, '
            f'Channel = {self.__channel}, '
            f'Volume = {displayed_volume}'
        )