from telethon import events
from telethon.tl.types import Message
from typing import Optional
from ..core.utils import KomaruContext
from ..core.loader import ModuleManager, add_command
from ..core.config import KomaruConfig
from telethon import TelegramClient

MODULE_META = {
    "name": "neofetch",
    "author": "Komaru",
    "description": "Показывает информацию о боте в стиле neofetch.",
    "commands": [
        {
            "name": "neofetch",
            "aliases": ["nf"],
            "description": "Показать информацию о боте."
        }
    ]
}

def setup(client: TelegramClient, cfg: KomaruConfig, ctx: KomaruContext, manager: ModuleManager):
    async def neofetch_handler(event: events.NewMessage.Event, ctx: KomaruContext, args: Optional[str]):
        msg: Message = event.message
        
        # Просто красивый ASCII-арт с информацией
        ascii_art = """
    ╔══════════════════════════════════════════════════════════════════════════════════╗
    ║                                                                                ║
    ║     ███╗   ██╗███████╗ ██████╗ ██╗   ██╗███████╗██████╗ ███████╗██████╗       ║
    ║     ████╗  ██║██╔════╝██╔═══██╗██║   ██║██╔════╝██╔══██╗██╔════╝██╔══██╗      ║
    ║     ██╔██╗ ██║█████╗  ██║   ██║██║   ██║█████╗  ██████╔╝█████╗  ██████╔╝      ║
    ║     ██║╚██╗██║██╔══╝  ██║   ██║╚██╗ ██╔╝██╔══╝  ██╔══██╗██╔══╝  ██╔══██╗      ║
    ║     ██║ ╚████║███████╗╚██████╔╝ ╚████╔╝ ███████╗██║  ██║███████╗██║  ██║      ║
    ║     ╚═╝  ╚═══╝╚══════╝ ╚═════╝   ╚═══╝  ╚══════╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝      ║
    ║                                                                                ║
    ╠══════════════════════════════════════════════════════════════════════════════════╣
    ║  Имя бота:        Komaru Bot                                                   ║
    ║  Версия:          1.0                                                          ║
    ║  Модулей:         2                                                             ║
    ║  Запущен:         2025-12-01                                                   ║
    ║  Владелец:        @komaru                                                      ║
    ║  Язык:            Python 3.9                                                    ║
    ║  Библиотека:      Telethon                                                     ║
    ║  Система:         Linux (Ubuntu 20.04)                                         ║
    ╚══════════════════════════════════════════════════════════════════════════════════╝
        """
        
        await ctx.edit(msg, ascii_art)

    add_command(client, cfg, ctx, "neofetch", neofetch_handler, for_owner_only=False, aliases=["nf"])