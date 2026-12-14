package Tienda;
import java.util.ArrayList;
import java.util.List;
import java.util.function.Function;

import Tienda.Domain.IPersistence;

public class PersistenceMemoryRAM<T> implements IPersistence<T>{
    private final List<T> memory = new ArrayList<>();

    private final Function<T, String> idExtractor;

    public PersistenceMemoryRAM(Function<T, String> idExtractor) {
        this.idExtractor = idExtractor;
    }

    @Override
    public boolean create(T some) {
        memory.add(some);
        return true;
    }

    @Override
    public boolean delete(String id) {
        return memory.removeIf(
                item -> idExtractor.apply(item).equals(id)
        );
    }

    @Override
    public boolean update(T some) {

        String id = idExtractor.apply(some);

        for (int i = 0; i < memory.size(); i++) {

            if (idExtractor.apply(memory.get(i)).equals(id)) {
                memory.set(i, some);
                return true;
            }
        }

        return false;
    }

    @Override
    public List<T> read() {
        return new ArrayList<>(memory);
    }
    
}
