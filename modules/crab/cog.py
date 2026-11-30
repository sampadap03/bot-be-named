from nextcord.ext import commands

from utils import command_predicates, discord_utils, sheets_constants, solved_utils

"""
Crab module. Channel-only puzzle status commands (no Google Sheets involved).
Split out of Discord Channel Management so they do not clutter the sheet modules in ~help.
See module's README.md for more.
"""


class CrabCog(commands.Cog, name="Crab"):
    """
    Mark puzzle channels as solved/unsolved without touching any sheet.
    """

    def __init__(self, bot):
        self.bot = bot

    ################################
    # SOLVED COMMANDS WITHOUT SHEETS #
    ################################

    @command_predicates.is_solver()
    @commands.command(name="solved", aliases=["solvedcrab"])
    async def solved(self, ctx: commands.Context):
        """Changes channel name to solved-<channel-name>

        Note that if you use more than 2 channel renaming commands quickly, Discord automatically stops any more channel-name changes for 10 more minutes. Those channels will have to be renamed manually, or wait for the full 10 mins.

        Permission Category : Solver Roles only.
        Usage: `~solved`
        """
        status = "Solved"
        status_prefix = sheets_constants.status_dict.get(status).get("prefix_name")
        embed = await solved_utils.status_channel(ctx, status_prefix)
        if embed is not None:
            await discord_utils.send_message(ctx, embed)

    @command_predicates.is_solver()
    @commands.command(name="solvedish", aliases=["solvedishcrab"])
    async def solvedish(self, ctx: commands.Context):
        """Changes channel name to solvedish-<channel-name>

        Note that if you use more than 2 channel renaming commands quickly, Discord automatically stops any more channel-name changes for 10 more minutes. Those channels will have to be renamed manually, or wait for the full 10 mins.

        Permission Category : Solver Roles only.
        Usage: `~solvedish`
        """
        status = "Solvedish"
        status_prefix = sheets_constants.status_dict.get(status).get("prefix_name")
        embed = await solved_utils.status_channel(ctx, status_prefix)
        if embed is not None:
            await discord_utils.send_message(ctx, embed)

    @command_predicates.is_solver()
    @commands.command(name="backsolved", aliases=["backsolvedcrab"])
    async def backsolved(self, ctx: commands.Context):
        """Changes channel name to backsolved-<channel-name>

        Note that if you use more than 2 channel renaming commands quickly, Discord automatically stops any more channel-name changes for 10 more minutes. Those channels will have to be renamed manually, or wait for the full 10 mins.

        Permission Category : Solver Roles only.
        Usage: `~backsolved`
        """
        status = "Backsolved"
        status_prefix = sheets_constants.status_dict.get(status).get("prefix_name")
        embed = await solved_utils.status_channel(ctx, status_prefix)
        if embed is not None:
            await discord_utils.send_message(ctx, embed)

    @command_predicates.is_solver()
    @commands.command(name="unsolved", aliases=["unsolvedcrab"])
    async def unsolved(self, ctx: commands.Context):
        """removes one of the solved prefixes from channel name

        Discord allows 2 renames per channel every 10 minutes. If it holds this one back, I'll say so and rename the channel when Discord allows it.

        Permission Category : Solver Roles only.
        Usage: `~unsolved`
        """
        embed = await solved_utils.status_remove(ctx)
        if embed is not None:
            await discord_utils.send_message(ctx, embed)


def setup(bot):
    bot.add_cog(CrabCog(bot))
