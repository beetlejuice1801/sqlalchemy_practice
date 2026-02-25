from sqlalchemy.orm import Session, joinedload, selectinload
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
import random
import asyncio

from models import async_session, Post, Tag, User, Base, async_engine


async def get_all_users(session: AsyncSession) -> list[User]:
    statement = select(User).order_by(User.id)
    result = await session.scalars(statement)
    return list(result.all())


async def get_all_tags(session: AsyncSession) -> list[Tag]:
    statement = select(Tag).order_by(Tag.name)
    result = await session.scalars(statement)
    return list(result.all())


async def create_users(session: AsyncSession) -> list[User]:
    usernames = ["john", "bob", "kyle", "alice", "kate"]
    users = [
        User(
            username=username,
            email=f"{username}@email.com",
            full_name=f"Full Name {username} - {idx}",
        )
        for idx, username in enumerate(usernames, start=1)
    ]
    session.add_all(users)
    print("all users before commit:", users)
    await session.commit()
    print("all users after commit:", users)

    return users


# Другие возможные теги.
tag_django = "django"
tag_fastapi = "fastapi"
tag_flask = "flask"
tag_docker = "docker"
tag_pytest = "pytest"
tag_coroutines = "coroutines"

# Названия постов и уникальные теги.
titles_with_tags = (
    (
        "Оптимизация производительности Django приложений и ускорение тестов",
        (
            tag_django,
            tag_pytest,
            "optimization",
        ),
    ),
    (
        "Flask vs FastAPI vs Django: сравнение подходов",
        (
            tag_flask,
            tag_fastapi,
            tag_django,
            tag_coroutines,
        ),
    ),
    (
        "Работа с асинхронностью в Django",
        (tag_coroutines, tag_django),
    ),
    (
        "Использование Docker для деплоя Flask приложения",
        (
            tag_docker,
            tag_flask,
            "deployment",
        ),
    ),
    (
        "Автоматическое тестирование FastAPI с pytest",
        (
            tag_fastapi,
            tag_pytest,
            "automation",
        ),
    ),
    (
        "Управление зависимостями в Python проектах",
        ("virtualenv",),
    ),
)


async def create_tags(session: AsyncSession) -> list[Tag]:
    tags_names = set()
    for _, tags in titles_with_tags:
        tags_names.update(tags)

    tags = [Tag(name=name) for name in tags_names]
    session.add_all(tags)
    await session.commit()

    return tags


async def create_posts(session: AsyncSession) -> list[Post]:
    users: list[User] = await get_all_users(session)
    tags: list[Tag] = await get_all_tags(session)
    selected_users = random.sample(users, 3)
    available_posts_info = list(titles_with_tags)
    tags_map = {tag.name: tag for tag in tags}
    posts = []
    for idx, user in enumerate(selected_users, start=1):
        items = [available_posts_info.pop() for _ in range(idx)]

        for title, tag_names in items:
            post = Post(
                title=title,
                text=f"Контент поста {title!r}",
                user=user,
            )
            for tag_name in tag_names:
                tag = tags_map[tag_name]
                post.tags.append(tag)
            posts.append(post)

    session.add_all(posts)
    await session.commit()
    return posts


async def create_values():
    async with async_session() as session:
        await create_users(session)
        await create_tags(session)
        await create_posts(session)


async def show_posts_with_authors(session: AsyncSession):
    statement = (
        select(Post)
        .options(
            # к одному всегда joinedload
            joinedload(Post.user),
        )
        .order_by(Post.id)
    )
    result = await session.scalars(statement)
    posts = result.all()
    for post in posts:
        print("-", post)
        print(" by", post.user)


async def show_users_with_posts(session: AsyncSession):
    statement = (
        select(User)
        .options(
            # для "ко многим" всегда selectinload
            selectinload(User.posts),
        )
        .order_by(User.id)
    )
    result = await session.scalars(statement)
    users = result.all()
    for user in users:
        print(user)
        for post in user.posts:
            print("-", post)


async def show_posts_with_authors_and_tags(session: AsyncSession):
    statement = (
        select(Post)
        .options(
            # к одному всегда joinedload
            joinedload(Post.user),
            selectinload(Post.tags),
        )
        .order_by(Post.id)
    )
    result = await session.scalars(statement)
    posts = result.all()
    for post in posts:
        print("-", post)
        print(" by", post.user)
        print(" +", [tag.name for tag in post.tags])


async def show_users_with_posts_and_tags(session: AsyncSession):
    statement = (
        select(User)
        .options(
            # для "ко многим" всегда selectinload
            selectinload(User.posts).selectinload(Post.tags),
        )
        .order_by(User.id)
    )
    result = await session.scalars(statement)
    users = result.all()
    for user in users:
        print(user)
        for post in user.posts:
            print("-", post)
            print(" >", [tag.name for tag in post.tags])


async def fetch_values():
    async with async_session() as session:
        await show_posts_with_authors(session)
        await show_users_with_posts(session)
        await show_users_with_posts_and_tags(session)
        await show_posts_with_authors_and_tags(session)


async def main() -> None:
    await create_values()
    # await fetch_values()


if __name__ == "__main__":
    asyncio.run(main())
