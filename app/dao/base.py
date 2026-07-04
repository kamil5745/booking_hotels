from sqlalchemy import insert, select, update

from app.database import async_session_maker


class BaseDAO:
    model = None

    @classmethod
    async def find_one_or_none(cls, **filter_by):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(**filter_by) # type: ignore
            result = await session.execute(query)
            return result.scalar_one_or_none()

    @classmethod
    async def find_by_id(cls, model_id: int):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(id=model_id) # type: ignore
            result = await session.execute(query)
            return result.scalar_one_or_none()

    @classmethod
    async def find_all(cls, **filter_by):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(**filter_by) # type: ignore
            result = await session.execute(query)
            return result.scalars().all()
        
    @classmethod
    async def add(cls, **data):
        async with async_session_maker() as session:
            query = insert(cls.model).values(**data).returning(cls.model) # type: ignore
            result = await session.execute(query)
            await session.commit()
            return result.scalar_one_or_none()

    @classmethod
    async def update(cls, model_id: int, **values):
        # Важно: не передавать id в values.
        values.pop("id", None)
        if not values:
            return None
        
        async with async_session_maker() as session:
            model = await session.get(cls.model, model_id)  # type: ignore
            
            if not model:
                return None
            
            for key, value in values.items():
                setattr(model, key, value)
            
            await session.commit()
            await session.refresh(model)

            return model
        
            # stmt = (
            #     update(cls.model)  # type: ignore
            #     .filter(cls.model.id == model_id) # type: ignore
            #     .values(**values)
            #     .returning(cls.model) # type: ignore
            # ) 
            # result = await session.execute(stmt)
            # await session.commit()
            # return result.scalar_one_or_none()
            
    @classmethod
    async def delete_one(cls, model_id: int, **filter_by):
        async with async_session_maker() as session:
            query = select(cls.model).filter_by(id=model_id, **filter_by) # type: ignore

            result = await session.execute(query)
            obj = result.scalar_one_or_none()

            if not obj:
                return False
            
            await session.delete(obj)
            await session.commit()
            return True